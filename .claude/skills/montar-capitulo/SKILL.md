---
name: montar-capitulo
description: >
  Use ao montar/remontar um capítulo da apostila MFC 3 em HTML (WeasyPrint).
  Converte a seção "conteúdo aprovado" do documento-mestre em um fragmento HTML
  no estilo-casa enxuto (v28), sem inventar nada (regra 2). Fonte verbatim:
  MFC3_Documento-mestre_da_revisao.md, seção 5.
---

# Montar capítulo — apostila MFC 3

Converte **uma seção de capítulo** do documento-mestre em um **fragmento HTML**
fiel, no estilo enxuto. Nunca inventa dose/corte/valor/ref: usa só o que está na
seção do capítulo. Onde o mestre disser "pendente", escreva "pendente".

## Entrada e saída
- **Entrada:** o intervalo de linhas da seção do capítulo em
  `apostila-mfc3/fonte/MFC3_Documento-mestre_da_revisao.md` (seção 5).
- **Saída:** um arquivo por capítulo em `apostila-mfc3/caps/capNN.html` (NN com
  zero à esquerda), **fragmento** — começa em `<section class="page-break">` e
  termina em `</section>`. Sem `<html>`, `<head>` ou `<body>`.
- Template-ouro já pronto e fiel: `apostila-mfc3/sample.html` (Cap. 1 Asma) —
  **copie a estrutura e as classes dele**. CSS: `apostila-mfc3/style.css`.

## Regra 2 (inviolável)
- Transcreva valores exatamente como no mestre (doses, cortes, %, escores, anos de diretriz).
- **Não** imprima os rótulos de fonte `[Prof.]`, `[Lousa]`, `[GINA 2026]` etc. no corpo — eles guiam ênfase/cor, não vão no texto (veja o Cap. 1). A divergência vira a caixa `box-diverg`.
- Não acrescente conteúdo que não esteja na seção. Faltou e o mestre marca "pendente" → escreva "pendente".

## Ordem fixa do capítulo (molde)
1. `div.chap-open` → `div.chap-num` (número), `div.chap-title` (título), `div.stars` (★★★/★★/★).
2. `div.cards` → dois `div.card`: "Neste capítulo" e "Cai assim" (use `div.ui-h` no título de cada).
3. **Fluxograma principal** (`div.flow`): construir os nós a partir da notação do mestre (ver abaixo).
4. `<h2>Nível 1</h2>` → caixas rotuladas na ordem natural do conteúdo:
   - `box box-prova` ("Alto rendimento em prova") — diagnóstico/critérios.
   - `box box-conduta` ("Conduta — …") — tratamento/etapas.
   - `box box-alerta` ("Alerta — …") — gravidade/emergência.
5. **Tabela-síntese** (`<table>` com `<caption>`) quando o mestre trouxer uma (doses/cortes/metas).
6. `<h2>Nível 2</h2>` → `ul.small` com os itens de Nível 2.
7. **Fluxograma 2** se o mestre listar 1-2/2-2 etc.
8. `box box-caso` ("Caso que caiu (<código>)").
9. `box box-pegadinha` ("Pegadinhas do professor").
10. `box box-mnemonico` ("Mnemônico") — só se houver.
11. `box box-autoteste` ("Autoteste") com `ol.small`.
12. `box box-diverg` ("Diretriz × prova (<código/tema>)") — a seção DIRETRIZ × PROVA do mestre.
13. `div.answers` — "Respostas do autoteste:" (do mestre).

## Classes disponíveis (style.css)
- Caixas: `box` + uma de `box-prova box-conduta box-alerta box-def box-pegadinha box-caso box-autoteste box-mnemonico box-diverg`; dentro: `div.lbl` (rótulo) + `div.bd` (corpo).
- Marca-texto (grife a **frase inteira** do critério, não só a palavra): `hl-y` (dado de prova/critério), `hl-r` (alerta), `hl-g` (valor normal/conduta correta), `hl-b` (definição/mecanismo).
- Fluxograma: `div.flow > div.fc`; nós `fc-node` + `fc-start` (início, marinho), `fc-q` (pergunta/decisão, amarelo), `fc-do` (conduta, verde), `fc-alert` (emergência, vermelho). Setas `div.fc-arrow` (`▼`, com `<small>` para o rótulo do ramo). Ramos paralelos: `div.fc-row > div` (cada coluna com sua seta + nó). Legenda: `div.leg`.
- Texto: `<h2>` (seção), `<p>`, `<ul>/<ol>`, `.small`, `.muted`, `<b>`, `<i>`. Use `µ`, `≥`, `≤`, `×`, `→`, `₁`, `₂`, subíndices e `&lt;`/`&gt;` corretamente.

## Fluxograma a partir da notação do mestre
O mestre escreve: `[Início] … → [Pergunta] …? → SIM: … / NÃO: … → [Conduta] … → [Alerta] …`.
Converta: `[Início]`→`fc-node fc-start`; `[Pergunta]`→`fc-node fc-q`; ramos `SIM/NÃO` ou `0/1–2/3–4`→`fc-row` com colunas, cada uma com `fc-arrow><small>rótulo` e o nó do ramo; `[Conduta]`→`fc-do`; `[Alerta]`/vermelho→`fc-alert`. Copie a legenda e as Fontes do mestre em `div.leg` ("Fluxograma N-M — … Elaboração própria. Fontes: …").

## Fidelidade e enxugamento
- Espelhe o nível de detalhe do Cap. 1: enxuto, sem repetir o fluxograma em prosa.
- Uma caixa por função; não empilhe caixas redundantes.
- Respeite o teto de páginas do capítulo (o mestre indica, ex. "6 p."): se faltar espaço, corte Nível 2 antes de Nível 1.
