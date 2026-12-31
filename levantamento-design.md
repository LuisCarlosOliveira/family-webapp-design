# Levantamento de Design — Webapp da Família Oliveira & Mendes

**Data:** 2026-12-30
**Estado da investigação:** frente FamilySearch 47af4336 ainda ativa; dados atuais consolidados: **51 pessoas · 10 gerações (séc. XVIII–XXI) · 23 famílias · 14 fontes primárias**.
**Base de dados:** `data/family-data.json` (extraída e verificada do GEDCOM oficial `oliveira_mendes_family_tree.ged`; gerações propagadas a partir do probando @I1@ = G1).
**Pesquisa de design:** 7 missões em `research/01–07-*.md` (designeer.xyz, layouts e 9 produtos, Pinterest/Dribbble/estudos de caso, análise das 2 imagens de referência, UX arquivística, tecnologia do diagrama, identidade portuguesa). Este documento sintetiza tudo em decisões.

---

## 1. Conceito — «Assento, com um fio encarnado»

| Concept Card | |
|---|---|
| **Idea** | A família como livro de assentos: cada pessoa é um registo, cada relação um fio que se segue até 1801. |
| **Metáfora** | O arquivo paroquial do Minho: papel de algodão, tinta ferrogálica, os fios encarnados dos lenços de namorados. |
| **Signature moment** | Selecionar uma pessoa **acende o fio encarnado da linhagem** até à origem; todo o resto da árvere recua. Funciona em qualquer ecrã. |
| **Emotion** | «Encontrar os teus num livro de 1801.» Arquivo vivo, não um dashboard. |
| **Motion verb** | Desdobrar como fio; assentar como papel. |
| **Screenshot** | O diagrama com o fio aceso de Luís Carlos (1991) até Manoel da Costa × Custodia Maria (Lagares, 1801). |

Base estrutural: conceito **ASSENTO** (livro de registos, arquivo editorial). Camada narrativa: conceito **SINAL** (o fio encarnado como linhagem; a Roda como medalhão — a família tem uma exposta da Roda de Guimarães, G6). Modo escuro «sala de arquivo» do conceito **FIO & GRÃO** para ver scans. O conceito **MÓDULO AZUL** fica como alternativa futura para um modo «explorar».

---

## 2. Sistema visual

### 2.1 Paleta (tokens)

| Papel | Hex | Uso |
|---|---|---|
| `--papel` | `#F5EFE4` | Fundo geral (papel de arquivo) |
| `--pagina` | `#E7DBC8` | Superfícies elevadas (fólios, painéis) |
| `--tinta` | `#2B2520` | Texto principal (contraste ~12:1 sobre papel) |
| `--sepia` | `#6F4F37` | Tinta de apoio: linhas do diagrama, metadados |
| `--musgo` | `#56634A` | Cor de ramo (linha da Costa/Lagares) |
| `--fio` | `#8A3A32` | **Encarnado do fio de linhagem** — só para o caminho selecionado |
| `--azul-arquivo` | `#3F5D73` | Cor de ramo (Mendes/Vaz) + links/ações |
| `--ocre` | `#C39445` | Cor de ramo (Corrêa) + realce de transcrição |
| `--tinta-cls` | `rgba(43,37,32,.45)` | Conteúdo recuado (não selecionado) |

Modo escuro «sala de arquivo» (ver scans): fundo `#0B0E0D`, texto `#EAE7DD`, fio passa a ouro `#C4A15A`.
Sem puros `#000`/`#fff`. Máx. **4 cores de ramo** (Teixeira/Oliveira = sépia, Mendes/Vaz = azul, Corrêa = ocre, da Costa = musgo), usadas **só em filetes, linhas e selos** — nunca em preenchimentos de cartão nem contornos por sexo.

### 2.2 Tipografia

| Registo | Fonte | Regras |
|---|---|---|
| Display (títulos de era, nomes no foco) | **Fraunces** 300–600 | Tracking negativo nos tamanhos grandes; títulos de contexto são a «voz forte» (parca) |
| UI e corpo | **Instrument Sans** 400–600 | 16–18px, leading 1,5; nomes em maiúsculas pequenas com tracking são a «voz documental» |
| Assinaturas/citações curtas | **Pinyon Script** | Só em momentos pontuais (assinatura do pároco, epígrafes). **Nunca** em transcrições nem navegação |

Transcrições: Instrument Sans com itálico; incertezas `[ilegível]`/`[Lopes?]` com sublinhado pontilhado. Datas de arquivo em números tabulares.
Produção: **self-host via Fontsource** (offline). Mockups: Google Fonts CDN, com fallback serif declarado (transição documentada).

**Alternativas verificadas (2.ª ronda, `research/10`):** A · **Newsreader + Karla + Petit Formal Script** (Google, OFL, baixo risco — convergente com o conceito Sinal da 1.ª ronda) · B · Cormorant Garamond + Cabin + Italianno (renascentista, frágil em tamanhos pequenos de UI) · C · **Sentient + Author + Pencerio** (Fontshare, o mais distinto; licença não-OFL a confirmar). A decisão faz-se por comparação visual: o mockup ganha um **toggle tipográfico independente das variantes de cor** (`?f=atual|a|c`).

### 2.3 Motion

- **Abertura:** desenho progressivo da árvore, geração a geração (G10→G1, ~900ms total, stagger 40ms); `prefers-reduced-motion` → revelação instantânea.
- **Signature:** fio de linhagem desenha-se com `stroke-dashoffset` (~700ms, ease-out); resto esbate para `--tinta-cls`.
- **Hover:** realce do nó + subida de contraste das linhas que o tocam; nunca só troca de cor em alvos primários.
- **Transições de ecrã:** papel que assenta (translateY subtil + fade 300ms), sem cortes duros.
- Um só relógio/easing family; coisas grandes mais lentas que as pequenas.

---

## 3. Arquitetura — 5 ecrãs + 2 modos

```
E1 Entrada (livro de assentos) → E2 Diagrama (ampulheta de casal) ⇄ E3 Perfil ⇄ E4 Documento
                                                            ↘ E5 Vidas em paralelo
Modos à parte: Panorama (leque) · Impressão (póster vetorial)
```

Barra superior persistente: 5 secções + pesquisa ⌘K + toggle modo escuro (sala de arquivo). Inspector lateral persistente no E2/E3/E4.

---

## 4. E2 Diagrama — vista principal (especificação)

**Layout: ampulheta de casal, vertical**, centrada no casal-charneira **Carlos Manuel Teixeira de Oliveira × Maria Emília da Silva Mendes** (G2). Acima: dois ramos de ascendentes (Oliveira/Teixeira documentado até G10; Mendes/Vaz até G3 — a assimetria é honesta e o vazio vira narrativa: «o ramo Mendes aguarda o fecho da investigação»). Abaixo: descendência comum (G1, Luís Carlos).

- **Faixas de geração datadas** (padrão MacFamilyTree): `G10 · séc. XVIII`, `G9 · c. 1770–1830`, … `G3 · 1933`, com respiro entre bandas; datas seguras onde há documento. Os vazios entre bandas recebem **títulos de contexto**: «Lagares, séc. XVIII», «Pontido, Pombeiro», «Travanca, Amarante».
- **Nós sem cartões:** medalhão limpo para todos; o nome em maiúsculas pequenas + anos por baixo. Sem fotografia (ainda): **placeholder tipográfico** (iniciais + anos + lugar). Exceção: **Maria Exposta** recebe o **medalhão da Roda** (círculo duplo com marca de roda) — a moldura é um privilégio, não um ruído.
- **Casais:** dois pequenos círculos entrelaçados (sépia) entre os cônjuges; barra de irmãos por baixo, com pequenos enrolamentos nos nós de queda.
- **Linhas:** ortogonais finas 1,25px, `--sepia` a 45%; cantos suavizados. União = contínua. Em repouso todas iguais.
- **Fio encarnado:** ao selecionar, o caminho até à origem (e descendentes) acende em `--fio` 2,5px; resto esbate. Chips «Ver pais» clicáveis para subir sem arrastar.
- **Colaterais visíveis:** irmãos no mesmo nível (as duas Rosa Teixeira, João Teixeira, Thereza Correia) com contagem de descendência colapsável.
- **Zoom semântico:** longe = medalhão + nome; médio = + anos, lugar; perto = + ofício, cônjuge, chips de fonte. Não mostrar tudo de uma vez.
- **Navegação:** ↑↓ percorre nós, ↵ abre perfil, Esc limpa foco, ⌘K pesquisa (pessoas, paróquias, refs PFLG), Home volta ao casal-charneira. Minimap discreto + régua lateral de gerações clicável.
- **Scrubber temporal** 1801→2026 na margem: acende gerações progressivamente (partilhado com E5).
- **«Como se ligam»** (2.ª ronda, `research/08`): modo de duas seleções — clicar duas pessoas **nomeia o parentesco em linguagem viva** («a tua trisavó», «primos por João Corrêa») e acende o fio até ao antepassado comum. Nunca jargão em UI: zero «indivíduo», zero índice Sosa; controlos primários com palavras, não ícones.

**Tecnologia:** mockup = SVG hand-laid com posições pré-computadas das bandas (51 nós, vanilla JS). Produção = **d3-dag** (DAG nativo, lida com o modelo FAM e casamentos múltiplos, ms a 184 nós) + **d3-zoom** + camada SVG própria (nós como DOM focável) — tudo MIT e offline. React Flow 13 é a alternativa React. **Fora:** GoJS (comercial), d3-hierarchy (1 pai por nó), elkjs (bloqueia o main thread). SVG aguenta ~2000 nós @30fps — sobra para 300.

---

## 5. E3 Perfil de pessoa

Cabeçalho: nome próprio em Fraunces grande; apelidos em maiúsculas pequenas; anos, freguesia-lugar, ofício (`jornaleiro`, `tecedeira`, `lavrador caseiro`, `governo de casa` — o vocabulário real dos assentos).

- **Factos como linhas de assento** (não cards): Nascimento · Baptismo · Casamento · Óbito · Residências (Rapozeira→Deveza, etc.), cada um com **chip de fonte** que abre o documento na região exata.
- **Estados de evidência:** afirmado (tinta cheia) · inferido (itálico + etiqueta) · mencionado (sépia claro) · controvertido (ocre + nota). Ex.: a segunda Rosa «primeira d'este nome» → controvertido, com a nota.
- **Relações com papel:** pais, cônjuges, irmãos, filhos como etiquetas clicáveis; «neste documento: batizando, pai, mãe, padrinhos, celebrante».
- **Mini-árvore local** (3 gerações à volta) no cabeçalho, com o fio aceso até essa pessoa.
- **Caso especial Maria Exposta:** medalhão da Roda + nota narrativa («da Roda de Guimarães, governo de caza», PFLG15/001/0012) — o momento mais humano do arquivo.
- **Linha de memória** (2.ª ronda): entrada opcional distinta das linhas de assento — «quem contou», texto ou voz; os factos documentais e as memórias nunca se misturam; no E4 vivem como **marginalia do fólio**.
- **Parentesco no inspector:** «tua trisavó paterna», nunca «Paternal 3rd great-grandmother» — o rótulo deriva de geração + sexo (G2 pai/mãe, G3 avô/avó, G4 bisavô/bisavó, G5 trisavô/trisavó, G6 tetravô/tetravó, G7 pentavô/pentavó, G8 hexavô/hexavó, G9 heptavô/heptavó, G10 octavô/octavó); a nota bruta do arquivo fica acessível em disclosure secundário.

Pessoas fortes para demonstrar: **Ignacio Teixeira** (1869, Monte; 4 fontes cruzadas), **Maria Exposta**, **Vicente Teixeira/Rodrigues** (1835, Arregaça; aka resolvido), **Thereza Correia** (1868–1940, Pontido).

---

## 6. E4 Visualizador de documento

**O fólio é o endereço, não a página:** título sempre «PFLG15/001/0012 · fl. 77–77v · assento n.º 19» (nunca «3/200» nem nome de ficheiro).

- **Layout:** scan à esquerda (papel físico com relevo e luz rasante, 100% CSS no mockup, marcado como placeholder), **transcrição à direita com alinhamento bidirecional** (clicar na linha leva ao sítio do scan e vice-versa; ocre a destacar a linha ativa).
- **Toggle num gesto:** scan ↔ transcrição ↔ citação.
- **Dois níveis de leitura:** diplomática (grafia original: «Sam Verissimo», «n'esta») e atualizada (abreviaturas desenvolvidas à parte, `[?]` preservado).
- **Citação em 3 camadas, copiável:** (1) arquivo: ADPRT, fundo paroquial, livro, cota, fólio, n.º, data; (2) fonte digital: URL DigitArq + data de consulta; (3) transcrição: autor/versão.
- **Pessoas no documento** com papéis clicáveis → perfil.
- **«Como sabemos isto»** (6 passos: pergunta → documento → leitura → interpretação → corroboração → limites) para os elos entre gerações — ex.: como é que o assento de 1868 prova os pais de João Corrêa.
- Zero chrome de arquivo institucional: nenhum «A atualizar…», nenhum botão sem nome.
- **Âncora de assento (2.ª ronda, `research/11`):** abrir pelo chip de fonte enquadra a região citada com 12–15% de margem, contorno 2px e chip «Assento n.º 19 · fl. 77v ×»; `Esc`/«Ver fólio inteiro» limpa; painel direito em **separadores contextuais** (Transcrição · Nomes e papéis · Ficha · Citação).
- **Incerteza tipográfica:** conjecturas (`[Lopes?]`) com sublinhado pontilhado; abreviaturas desenvolvidas em itálico («Sam» → São); `[ilegível]` literal; a imagem é sempre a prova.
- **Produção (pós-investigação):** tiles DZI locais + OpenSeadragon embutido (sem CDN), pré-carga dos fólios adjacentes a 480/1200px, atalhos `←/→ + - 0 F I N T`, service worker «Guardar este caderno»; licença CC BY-SA das imagens DigitArq a confirmar por documento antes de incorporar.

Documento âncora para o mockup: **S12** (baptismo de Thereza, Pontido, 1868 — prova G7 Corrêa + a Roda). Transcrição completa já está em `family-data.json`.

---

## 7. E5 Vidas em paralelo (timeline)

Eixo 1801–2026; **uma barra de vida por pessoa** (cor do ramo em filete; o caminho em foco acende a encarnado). Eventos por cima: baptismo ◦, casamento ⚭, óbito ✝ — cada um com chip de fonte clicável. Scrubber partilhado com o diagrama. Cliques → perfil ou documento. Ausência de datas = barra tracejada até aos limites estimados (honestidade visual das lacunas).

---

## 8. E1 Entrada (hero)

- **Livro de assentos:** uma capa/índice tipográfico que se abre (flip subtil) para o diagrama; contagem viva: «51 pessoas · 10 gerações · 14 fontes primárias · 1801—».
- **Versão estática acessível** ao lado (revelação instantânea para reduced-motion/SEO/crawlers).
- O tronco ilustrado (metáfora botânica da referência Tonfotos) aparece **só aqui**, como gravura discreta — nunca na árvore funcional.
- Sem loader teatral (>2,6s proibido); o primeiro frame já é o melhor frame.
- **Assets verificados com licença (2.ª ronda, `research/09`):** estampa «Antigo Terreiro da Misericórdia, Guimarães (1863)» (domínio público, Wikimedia Commons) como duotone sépia a 10–15% no hero — a âncora visual de Guimarães; texturas de papel ambientCG (**CC0**) a 4–6% `multiply`; capa em pergaminho (CC BY 2.0, crédito no colofão); gravura «Entre Douro e Minho» (BND, termos a confirmar) como base do minimapa; David Rumsey Cary 1801 é CC BY-NC-SA (só mockup/investigação, nunca produção). **Roda de Guimarães:** sem fotografia em acesso livre — o medalhão vetorial mantém-se; a Roda dos Açores (domínio público) é apenas referência morfológica, não prova.

---

## 9. Modos à parte

- **Panorama:** leque semicircular 5–7 gerações (bom para ver lacunas de um relance; só nomes + anos) — exportável.
- **Impressão:** póster vetorial próprio (ampulheta horizontal ou leque) gerado dos mesmos dados, para pendurar — herdeiro do postal vitoriano mas com a nossa identidade. **QR no póster** (2.ª ronda): cada pessoa leva um QR que abre o fólio exato no E4 (`/doc/…/fl-77v?assento=19`) — o papel impresso liga-se ao arquivo vivo.

---

## 10. Anti-padrões (vindos da pesquisa; proibidos)

1. Carvalho ilustrado com céu e fita como árvore funcional (Tonfotos: é um poster, não uma ferramenta).
2. Chrome SaaS: cards uniformes, sombras decorativas, badges sem significado, dashboard-mosaic.
3. Cor por género; 10 cores de geração; preenchimentos de ramo.
4. Lettering manual permanente em UI; micro-tipografia ilegível; textura por cima de texto pequeno.
5. «1/5» em vez de fólios; nomes de ficheiro em vez de assentos; linguagem de sistema visível.
6. 3D em perspetiva; all-in-one sem filtro; barras só de ícones.
7. Kitsch turístico português (azulejo literal, galo de Barcelos, filtros «vintage»).

---

## 11. Acessibilidade · offline · performance

- `role="tree"` + roving tabindex; focus ring visível em `--azul-arquivo`; navegação completa por teclado; alvos ≥24px.
- Contraste AA em tudo (tinta/papel ≈12:1; sépia/papel ≈7:1; encarnado sobre papel ≈7,4:1).
- `prefers-reduced-motion`: sem desenho progressivo, sem scrub suave, conteúdo 100% visível.
- **Produção 100% offline/static:** sem CDNs, fontes self-host (Fontsource), libs embutidas no bundle; funciona por `file://` como o painel atual.
- 51 nós agora, ~300 no limite: SVG com culling por bandas; deep-zoom de scans com OpenSeadragon embutido + tiles DZI quando as imagens reais chegarem.

---

## 12. Plano dos mockups (fase atual)

Ficheiro único `mockups/index.html` (vanilla, abre por `file://`), com **barra de variantes** (bottom bar + `?v=`):

| Variante | Direção |
|---|---|
| `assento` (default) | Papel claro, tinta ferrogálica, fio encarnado |
| `sinal` | Linho + fio encarnado dominante, Roda em evidência |
| `sala` | Escuro de arquivo (`#0B0E0D`/`#EAE7DD`), fio a ouro |

Conteúdo real de `data/family-data.json`: nomes, datas, lugares, ofícios, citações PFLG completas. Scan do documento = placeholder CSS declarado (as imagens DigitArq reais entram na produção, com os tiles). Fontes via Google Fonts CDN só no mockup (fallback declarado; produção self-host).

Critérios de aceitação: abre standalone sem erros de consola; 5 ecrãs navegáveis; fio de linhagem acende ao selecionar (signature moment funciona); variantes trocam só tokens CSS; reduced-motion respeitado; zero pedidos externos além das fontes.

---

## 13. Referências

- `research/01-designeer.md` — Stripe Press (livro 3D), MEK (arquivo como ficheiros), carimbos como estado, toggle rough↔final, papel físico, scrubber de ano, teclado de investigador.
- `research/02-tree-layouts.md` — taxonomia, 9 produtos, Gramps Web como modelo de interação, MacFamilyTree faixas datadas, FTM 4 cores.
- `research/03-pinterest-ui.md` — retrato com moldura humana, zoom semântico do cartão, tags de pais, uniões com traço semântico, timeline em barras de vida.
- `research/04-image-analysis.md` — pergaminho como canvas não como decoração, moldura como privilégio, dois regimes de retrato, conectores ortogonais finos, marginalia de arquivo.
- `research/05-archive-document-ux.md` — fólio como endereço, transcrição bidirecional, dois níveis de leitura, citação em 3 camadas, «como sabemos» em 6 passos.
- `research/06-tree-tech.md` — d3-dag/d3-zoom/SVG; family-chart para mockup; eliminações (GoJS, d3-hierarchy, elkjs).
- `research/07-portuguese-heritage.md` — conceitos Assento/Sinal/Fio & Grão/Módulo Azul, paletas e pairings verificados no Google Fonts.
- `research/08-tree-ui-cases.md` — 2.ª ronda de casos: Kindred (Como se ligam), Branchette (linguagem viva), Storied/Spomen/Remento (factos vs memória), Kinstories, GU272 (repouso de arquivo), kits Figma Community.
- `research/09-portuguese-references.md` — assets com licença verificada: Terreiro da Misericórdia 1863 (PD), texturas ambientCG (CC0), pergaminho (CC BY 2.0), mapas BND/Gallica/Rumsey, P06/Eduardo Aires como modelo «herança sem kitsch».
- `research/10-typography-alternatives.md` — pairings A/B/C com PT (cmap) verificado; quadro «manter Fraunces vs trocar».
- `research/11-record-viewer-ux.md` — DigitArq API confirmada, âncora de assento, separadores contextuais, incerteza tipográfica, teclado, offline por construção; práticas de produção do E4.
- Dados: `data/family-data.json` ← `oliveira_mendes_family_tree.ged` (GEDCOM 5.5.1, UTF-8).

---

## 14. Alternativas radicais de design (comparação lado a lado)

O mockup original (`index.html`) materializa o conceito **Assento**. Para a escolha de direção constrói-se `mockups/alternativas.html` com **três abordagens genuinamente distintas** — cada uma com o seu próprio layout de árvore, metáfora, paleta, tipografia e signature moment. Mesma DATA, mesmas pessoas (destaque: Maria Exposta), mesmo documento (S12): comparação honesta, maçã com maçã.

| | **Sinal** | **Fio & Grão** | **Módulo Azul** |
|---|---|---|---|
| Metáfora | O lenço bordado; o fio encarnado como estrutura. A Roda como porta de entrada narrativa. | A filigrana; a família como joia de ouro sobre veludo noturno. | O azulejo à Maria Keil; a grelha modernista, geométrica, luminosa. |
| Árvore | Ampulheta em pano de linho: nós como pontos de bordado num pano de grão visível; ligações como pontos corridos encarnados; gerações como faixas do pano. | **Radial:** probando no centro, anéis concêntricos por geração (G10 no anel exterior); casais adjacentes no ângulo; arcos de fio de ouro. | **Frisos de azulejos:** uma fiada de naipes quadrados por geração, conectores a 90° nas juntas; colapsar = painéis que deslizam. |
| Paleta | linho `#F1E8D8` · sombra `#D8C8B0` · tinta `#24211E` · **fio `#A63D33`** · azul de fita `#2E4D6B` · ocre `#C39445` · sálvia `#74806A` | **noite `#0C1A24`** · petróleo `#16313B` · marfim `#F3EBDD` · **ouro `#C4A15A`** · latão `#DDC48C` · granada `#7D2C35` · prata `#9DA9AB` | **cal `#F7F4EC`** · **cobalto `#1E4E79`** · turquesa `#3F8E9C` · verde-azulejo `#5F816C` · ocre `#D9A441` · terracota `#C06446` · grafite `#202528` |
| Tipografia | Newsreader + Karla + Playwrite PT | Bodoni Moda + Hanken Grotesk + Corinthia | Instrument Serif + Instrument Sans + Tangerine |
| Signature | **Costurar:** selecionar uma pessoa «costura» a linhagem nó a nó com um ponto de agulha que avança; incertezas (`[?]`) são nós no fio. | **Acender:** o caminho acende a ouro com uma varredura de brilho ao longo do traço; o resto esbate a petróleo. | **Esmaltar:** o cobalto «inunda» os azulejos da linhagem com brilho cerâmico; o resto dessatura. |
| Documento | Etiqueta de pano com carimbo | Placa de contraste com punções de ourives (citação como hallmark) | Etiqueta de museu com réguas cobalto |
| Risco/contenção | O mais emocional; conter o bordado para não cair em kitsch (nada de motivos literais de lenço). | O mais premium/noturno; texto pequeno sempre em marfim, nunca em ouro. | O mais moderno; cuidado para não parecer «app» genérica: a grelha é frieza com propósito. |

O **Assento** (`index.html`) continua a ser a 4.ª alternativa — papel de arquivo, com o toggle tipográfico Fraunces/Newsreader/Sentient. A decisão de direção é também a decisão tipográfica: cada abordagem traz o seu sistema de tipos embutido.

---

## 15. Refinamento das direções (2.ª vaga de referências: designeer + portfolios + GitHub)

Consolidação das frentes `research/12–16`. O que cada direção adota no passe de refinamento:

### Sinal (de `12-sinal-refs.md`)
- **Signature «costurar» com agulha real:** marcador SVG orientado pela tangente (`getPointAtLength()` + `atan2`) sincronizado com `stroke-dashoffset`; 0,6–1,2s, reversível; reduced-motion = estado final. Blueprint: WebDevPuneet + `studious-doodle`.
- **`[?]` = nó solto no fio**, nunca ícone de alerta.
- **Hero:** a Roda num **aro/bastidor de bordar**; um único fio encarnado desenha «Roda → Minho → 51 pessoas»; stitch-in contido no monograma/título.
- **Regra de contenção:** encarnado raro = foco (só linhagem ativa, nó selecionado, ação primária); resto em tinta/sálvia/azul de fita.
- **Ficha = passaporte de proveniência:** fonte, cota, lacunas declaradas, nº de evidências.
- **Execução:** grão de linho a 3–6%, `steps()` para ponto pontual, só `opacity/transform/stroke-dashoffset`.
- Guardrails: nada de motivos literais de lenço, filtros «bordado» sobre fotos, loops infinitos, scrapbook folclórico.

### Fio & Grão (de `13-fio-grao-refs.md`)
- **Signature «constelação familiar»** (padrão premiado Royal Constellations): clicar traaça/acende o caminho mais curto até ao probando; hover = pré-visualização discreta.
- **Varredura de ouro 1×** (nunca loop): traço base em latão + `linearGradient` mascarado que varre ao selecionar; reduced-motion = estático final.
- **Receita de ouro 6–8 stops** (`#6A4E22 → #C4A15A → #F1E3B2 → #8A6A2F`) só em monograma/títulos/traço ativo.
- **Hero «regra de horizonte»:** linha fina de latão, campo de pontos a 8–15% de opacidade, uma luz quente — peso em vez de brilho.
- **Radial estável:** anéis fixos; seleção esbate a petróleo, **nunca reorganiza**.
- **Citação como punções:** 3–5 cartuchos ([arquivo] [data] [tipo] [confiança] [monograma]), punções próprias.
- **Marcas ópticas a 3 escalas:** wordmark editorial · marca de nó radial · micro-punção (favicon).
- Guardrails: texto pequeno SEMPRE marfim/prata; sem glows infinitos; sem filigrana literal de catálogo.

### Módulo Azul (de `14-modulo-azul-refs.md`)
- **Hero «Cobalt Field»:** campo cobalto saturado onde os naipes são marcas de majólica branca; a contagem viva como inscrição de museu.
- **Padrão como moldura, não fundo:** réguas cobalto a enquadrar o painel do documento; o título-fólio («PFLG15/001/0012 · fl. 77–77v · n.º 19») como **friso estrutural**.
- **Friso por geração:** banda horizontal de naipes; colapsar = painel que desliza.
- **Textura de mosaico cortado** nas juntas; conectores a 90° como «costura» do mosaico.
- **Profundidade por camadas tonais planas** (cal → cobalto-claro → grafite), zero sombras.
- **Naipe técnico:** SVG `<pattern>` ou `repeating-conic-gradient()` + `mask`, 1 cor, 68px (refs: `hero-patterns`, `tessellate`, `css-doodle`).
- **Moldura cobalto como privilégio** no naipe da Maria Exposta.
- Guardrails: nada de azulejo literal/pintado, neobrutalismo errado, «app» genérica.

### Transversal (de `15-github-genealogy.md` + `16-github-aesthetics.md`)
- **Produção:** `topola` (ampulheta real, expanders, export SVG/PDF — modo Impressão), `webtrees-fan-chart`/`gedcom-svg-fanchart` (leque + póster), `Caleydo/lineage` (lifelines do E5), `bartfeenstra/betty` (valida a arquitetura estática/offline), `donatso/family-chart` (`setOnHoverPathToMain` = hover de linhagem em produção).
- **Princípio adotado no sistema:** «tinta = evidência, cor = significância» (found) — estados de evidência em tinta; foco e linhagem em cor.
- `rough.js` para o calor de tinta/carimbo nas etiquetas do Assento (contenção máxima).

### Novas referências
- `research/12-sinal-refs.md` · `research/13-fio-grao-refs.md` · `research/14-modulo-azul-refs.md` · `research/15-github-genealogy.md` · `research/16-github-aesthetics.md`
