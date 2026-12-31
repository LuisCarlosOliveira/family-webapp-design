#!/usr/bin/env python3
"""Throwaway tool: extract a clean JSON model from the Oliveira & Mendes GEDCOM 5.5.1.

The output (data/family-data.json) is what the design mockups consume: individuals,
families, primary sources with citations, computed generations, and summary stats.

Usage: python3 ged_to_json.py <in.ged> <out.json>
"""
import json
import re
import sys
from collections import Counter, deque

EVENT_TAGS = {"BIRT", "BAPM", "CHR", "DEAT", "BURI", "MARR", "RESI", "OCCU"}


def parse_line(raw):
    m = re.match(r"^(\d+)\s+(?:(@[\w]+@)\s+)?(\w+)(?:\s+(.*))?$", raw)
    if not m:
        return None
    return int(m.group(1)), m.group(2), m.group(3), m.group(4) or ""


def new_event(tag, value=""):
    ev = {"tag": tag, "date": "", "plac": "", "citations": [], "note": ""}
    if value:
        if value == "Y":
            ev["y"] = True
        else:
            ev["value"] = value
    return ev


def main(ged_path, out_path):
    individuals, families, sources, repos = {}, {}, {}, {}
    cur, cur_event, cur_name, cur_cite = None, None, None, None

    with open(ged_path, encoding="utf-8") as fh:
        for raw in fh:
            parsed = parse_line(raw.rstrip("\n"))
            if not parsed:
                continue
            level, xref, tag, value = parsed

            if level == 0:
                cur_event = cur_name = cur_cite = None
                cur = None
                if xref and tag == "INDI":
                    cur = {"x": xref.strip("@"), "rec": {"id": xref.strip("@"), "names": [], "sex": "", "events": [], "fams": [], "famc": [], "note": ""}}
                    individuals[cur["x"]] = cur["rec"]
                elif xref and tag == "FAM":
                    cur = {"x": xref.strip("@"), "rec": {"id": xref.strip("@"), "husb": "", "wife": "", "chil": [], "events": []}}
                    families[cur["x"]] = cur["rec"]
                elif xref and tag == "SOUR":
                    cur = {"x": xref.strip("@"), "rec": {"id": xref.strip("@"), "title": "", "author": "", "repo": "", "text": ""}}
                    sources[cur["x"]] = cur["rec"]
                elif xref and tag == "REPO":
                    cur = {"x": xref.strip("@"), "rec": {"id": xref.strip("@"), "name": "", "www": ""}}
                    repos[cur["x"]] = cur["rec"]
                continue

            if cur is None:
                continue
            rec, rtype = cur["rec"], None
            if cur["x"] in individuals:
                rtype = "INDI"
            elif cur["x"] in families:
                rtype = "FAM"
            elif cur["x"] in sources:
                rtype = "SOUR"
            elif cur["x"] in repos:
                rtype = "REPO"

            if level == 1:
                cur_event, cur_name, cur_cite = None, None, None
                if rtype == "INDI":
                    if tag == "NAME":
                        cur_name = {"raw": value, "givn": "", "surn": "", "type": ""}
                        rec["names"].append(cur_name)
                    elif tag == "SEX":
                        rec["sex"] = value
                    elif tag == "NOTE":
                        rec["note"] = value
                    elif tag == "FAMS":
                        rec["fams"].append(value.strip("@"))
                    elif tag == "FAMC":
                        rec["famc"].append(value.strip("@"))
                    elif tag in EVENT_TAGS:
                        cur_event = new_event(tag, value)
                        rec["events"].append(cur_event)
                elif rtype == "FAM":
                    if tag == "HUSB":
                        rec["husb"] = value.strip("@")
                    elif tag == "WIFE":
                        rec["wife"] = value.strip("@")
                    elif tag == "CHIL":
                        rec["chil"].append(value.strip("@"))
                    elif tag in EVENT_TAGS:
                        cur_event = new_event(tag, value)
                        rec["events"].append(cur_event)
                elif rtype == "SOUR":
                    if tag == "TITL":
                        rec["title"] = value
                    elif tag == "AUTH":
                        rec["author"] = value
                    elif tag == "REPO":
                        rec["repo"] = value.strip("@")
                    elif tag == "TEXT":
                        rec["text"] = value
                elif rtype == "REPO":
                    if tag == "NAME":
                        rec["name"] = value
                    elif tag == "WWW":
                        rec["www"] = value
                continue

            # level >= 2: attach to the innermost open context
            target_event = cur_event
            if rtype == "INDI" and cur_name is not None and tag in ("GIVN", "SURN", "TYPE"):
                cur_name[{"GIVN": "givn", "SURN": "surn", "TYPE": "type"}[tag]] = value
            elif tag == "SOUR" and target_event is not None:
                cur_cite = {"sour": value.strip("@"), "page": "", "note": ""}
                target_event["citations"].append(cur_cite)
            elif cur_cite is not None and tag == "PAGE":
                cur_cite["page"] = value
            elif cur_cite is not None and tag == "NOTE":
                cur_cite["note"] = value
            elif target_event is not None:
                if tag == "DATE":
                    target_event["date"] = value
                elif tag == "PLAC":
                    target_event["plac"] = value
                elif tag == "NOTE":
                    target_event["note"] = value

    # ---- compute generations: propagate from the proband (root = @I1@ = G1).
    # Parents = child + 1 (upward via FAMC); collateral siblings/children = parent - 1
    # (downward via FAMS). Max wins on conflict; unassigned people are reported.
    ROOT = "I1"  # proband/submitter in this GEDCOM
    gen = {ROOT: 1}
    queue = deque([ROOT])
    while queue:
        x = queue.popleft()
        g = gen[x]
        ind = individuals[x]
        for fid in ind["famc"]:
            fam = families.get(fid, {})
            for p in (fam.get("husb"), fam.get("wife")):
                if p and gen.get(p, 0) < g + 1:
                    gen[p] = g + 1
                    queue.append(p)
        for fid in ind["fams"]:
            fam = families.get(fid, {})
            for c in fam.get("chil", []):
                if c and gen.get(c, 0) < g - 1:
                    gen[c] = g - 1
                    queue.append(c)

    unassigned = [x for x in individuals if x not in gen]
    for x in individuals:
        individuals[x]["generation"] = gen.get(x, 0)

    gen_hist = Counter(ind["generation"] for ind in individuals.values())
    place_hist = Counter()
    for ind in individuals.values():
        for ev in ind["events"]:
            if ev["tag"] == "BIRT" and ev["plac"]:
                place_hist[ev["plac"].split(",")[0].strip()] += 1

    out = {
        "meta": {
            "title": "Oliveira & Mendes Family Tree",
            "source": ged_path,
            "generations": max(gen_hist) if gen_hist else 0,
            "counts": {
                "individuals": len(individuals),
                "families": len(families),
                "sources": len(sources),
                "repositories": len(repos),
            },
            "generationHistogram": {str(k): gen_hist[k] for k in sorted(gen_hist)},
        },
        "individuals": [individuals[k] for k in sorted(individuals, key=lambda s: int(re.sub(r"\D", "", s) or 0))],
        "families": [families[k] for k in sorted(families, key=lambda s: int(re.sub(r"\D", "", s) or 0))],
        "sources": [sources[k] for k in sorted(sources, key=lambda s: int(re.sub(r"\D", "", s) or 0))],
        "repositories": list(repos.values()),
    }

    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)

    print(f"individuals={len(individuals)} families={len(families)} sources={len(sources)} repos={len(repos)}")
    print(f"unassigned_generation={unassigned}")
    print(f"generations={dict(sorted(gen_hist.items()))}")
    print(f"top birthplaces={place_hist.most_common(8)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
