# TASK_STATE — Apostila MFC 3 (revisão de prova)

Atualizado: 08/12/2026 · Branch: claude/eloquent-planck-pxfh9l · Repo: Renato231993

## Objetivo
Gerar `MFC3 Revisao de prova.pdf` (≤ 85 p. A4) a partir do documento-mestre, seguindo as 5 etapas do prompt. Fonte única de conteúdo: `MFC3_Documento-mestre_da_revisao.md` (regra 2: não inventar dose/corte/valor/ref).

## Toolchain (decidida)
- Render: **WeasyPrint 70.0** (HTML + CSS paged media). `python3 build.py <in.html> <out.pdf>`
- QA visual: `pdftoppm -png -r 110 <pdf> build/pg`
- Ciência (verificação, sem alterar o corpo): conectores PubMed/Arca.

## Arquivos
- `style.css` — identidade visual (seção 1 do documento-mestre). Pronto.
- `sample.html` — amostra Etapa 2 (capa, sumário + Como estudar, Cap. 1 Asma com Fluxogramas 1‑1 e 1‑2, página de divergências). Pronto.
- `build.py` — renderizador. Pronto.
- `sample.pdf` — amostra renderizada (6 p.). Pronto.

## Progresso
- [x] Etapa 1 — leitura e plano (15 caps, 21 fluxogramas, partes fixas, teto 85 p.)
- [x] Verificação científica dos fatos-âncora do Cap. 1 (SABINA PMID 31949111; Beasley PMID 35230437)
- [x] Etapa 2 — amostra renderizada e conferida visualmente
- [ ] **AGUARDANDO APROVAÇÃO DA AMOSTRA** (checkpoint do prompt)
- [ ] Etapa 3 — montar os 15 capítulos + partes fixas
- [ ] Etapa 4 — passada de arte
- [ ] Etapa 5 — conferência final (≤85 p., 21 fluxogramas, 29 divergências, 51 questões, amostrar 15 doses)

## Próximo passo exato
Ao aprovar: montar `caps.html` do Cap. 2 (DPOC) ao 15 (Parasitoses) reusando `style.css`, mais partes fixas (Mapa de recorrência, 40 fatos, gabarito das 51, simulado, glossário). Numerar o sumário em 2 passadas.

## Pendências a resolver com ciência (lista do documento-mestre)
repetir ivermectina em 14 dias; eosinofilia ausente na hiperinfecção; clopidogrel na SCA pela APS/SAMU; encaminhar varizes "a partir de C3"; dose de flebotônico; texto da GOLD 2027; nitazoxanida/tinidazol fora da RENAME. (Marcar "pendente" se não confirmar.)
