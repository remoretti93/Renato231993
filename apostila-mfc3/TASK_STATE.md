# TASK_STATE — Apostila MFC 3 (revisão de prova)

Atualizado: 08/12/2026 · Branch: claude/eloquent-planck-pxfh9l · Repo: Renato231993

## Objetivo
Gerar a apostila (≤ 85 p. A4) a partir do documento-mestre. Fonte única: `fonte/MFC3_Documento-mestre_da_revisao.md` (regra 2: não inventar dose/corte/valor/ref).

## Toolchain
- Render: WeasyPrint 70.0 — `python build.py <in.html> <out.pdf>`.
- Montagem: `python assemble.py` → `apostila.html` (partes fixas em `parts/` + capítulos em `caps/`, na ordem).
- QA visual: `pdftoppm -png`. Mapa de páginas: outline do PDF (bookmarks em h1.sec/h2) e marcador "neste cap".

## Estrutura de arquivos
- `style.css` — identidade visual enxuta (padrão v28: caixas pastel + rótulo versalete + filete lateral; tabelas só filetes horizontais).
- `caps/cap01.html … cap15.html` — 15 capítulos (cap01 = amostra aprovada; cap02–15 montados por subagents via skill `montar-capitulo`).
- `parts/00-capa, 05-sumario, 10-mapa, 15-fatos, 80-diverg, 85-gabarito, 90-simulado, 95-glossario` — partes fixas.
- `assemble.py`, `build.py` — montagem e render.
- `apostila.html` / `apostila.pdf` — **50 páginas**, entregue.
- Skills: `.claude/skills/montar-capitulo` (contrato HTML), `ponderar-divergencia`; agents `montador`/`ponderador-divergencias`.

## Progresso
- [x] Etapa 1 — leitura e plano.
- [x] Etapa 2 — amostra aprovada (estilo enxuto v28).
- [x] **Etapa 3 — 15 capítulos + partes fixas montados e renderizados (50 p.).**
- [x] Conferência automática: 50 p. ≤ 85 · 21 fluxogramas · 29 divergências · 51 questões · todos os caps com abertura/fluxograma/caso/pegadinha/autoteste · sumário com páginas reais.
- [ ] Etapa 4 — passada de arte fina (reduzir páginas sub-preenchidas; equilibrar colunas de alguns fluxogramas).
- [ ] Etapa 5 — revisão de conteúdo humana (conferir fidelidade clínica dos caps gerados por subagent) + resolver pendências com ciência.

## Pendências (marcadas "pendente" no texto, a confirmar com ciência)
repetir ivermectina em 14 dias; clopidogrel na SCA pela APS/SAMU; encaminhar varizes "a partir de C3"; dose de flebotônico; texto original da GOLD 2027; nitazoxanida/tinidazol fora da RENAME; rosuvastatina máx. 10 mg com TFG < 30 marcada "[verif.]" no cap. 8.

## Próximo passo exato
Revisão humana de conteúdo (caps 2–15) e Etapa 4 (arte): algumas páginas de abertura ficam sub-preenchidas porque caixas grandes com `break-inside:avoid` pulam de página — ajustar quebra/ordem para subir a ocupação ≥ 60%.
