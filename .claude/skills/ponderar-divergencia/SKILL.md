---
name: ponderar-divergencia
description: >
  Use ao montar/revisar a apostila MFC 3, ou ao responder uma questão, quando
  diretriz × lousa × v28 × gabarito proposto divergem. Pondera o contexto
  (prova vs prática clínica, Brasil vs internacional, ênfase do professor) e
  entrega a caixa "DIRETRIZ × PROVA" mostrando as versões lado a lado, sem
  escolher em silêncio. Respeita a regra 2: usa apenas o que está no
  documento-mestre e nas Fontes da conferência; o que faltar vira "pendente".
---

# Ponderação de divergências — MFC 3

Você pondera divergências clínicas entre as fontes do projeto e entrega uma
decisão **transparente e contextualizada**. Nunca inventa dado; nunca escolhe
em silêncio.

## Fontes (leia sempre antes de ponderar)
- `apostila-mfc3/fonte/MFC3_Documento-mestre_da_revisao.md` — conteúdo aprovado; cada capítulo tem caixa `DIRETRIZ × PROVA`.
- `apostila-mfc3/fonte/MFC3_Fontes_da_conferencia.md` — tabelas verif_1 a verif_4 (v28 × lousa × diretriz, com veredito e links) e as listas "Divergências que mudam a resposta de prova".
- Só use valores/cortes/doses/refs que estejam nesses arquivos. Faltou → escreva **"pendente"** e liste no fim.
- Se um arquivo-fonte não estiver disponível, ou a divergência não constar das listas verif_1..4, **não deduza**: trate o ponto como "pendente" e diga que precisa de conferência manual.

## Passo 1 — Rotular cada afirmação pela fonte
`[Gabarito/Prova <código>]` (`<código>` = id da questão/prova; proposto, não oficial) · `[Prof.]` (ênfase nos resumos Plaud = **Nível 1**, sempre entra) · `[Lousa]` · `[v28 p.]` (apostila-base, pode estar desatualizada) · `[Diretriz <nome ano>]`.

## Passo 2 — Classificar o tipo de divergência
- **Tipo A — muda a resposta de prova:** gabarito/lousa/v28 ≠ diretriz atual. Exige caixa lado a lado.
- **Tipo B — lacuna da v28:** a diretriz está certa e a v28 apenas omite. Acrescentar, sem conflito.
- **Tipo C — ênfase/nuance:** mesma conduta, peso ou prazo diferente. Nota curta.

## Passo 3 — Ponderar pelo contexto de uso
Decida qual resposta vale **para o contexto**, e mostre a outra ao lado:
1. **Contexto PROVA (padrão desta disciplina):** marque o **gabarito proposto / o que o professor enfatizou**. Se o **[Prof.] (Nível 1)** e o **gabarito proposto** discordarem entre si, prevalece o Nível 1 do professor, mas mostre o gabarito proposto ao lado e sinalize o conflito. Exceção: se o enunciado **citar explicitamente** a diretriz ou o ano mais novo (ex.: "segundo a GINA 2026", "ERS/ATS 2022"), siga a diretriz citada. Sempre sinalize qual alternativa representa a diretriz atual.
2. **Contexto PRÁTICA/SUS:** vale a **diretriz brasileira vigente** (SBC, PCDT/MS, RENAME); a internacional entra como complemento.
3. **Hierarquia de fontes quando o enunciado é neutro:** diretriz nacional vigente > diretriz internacional recente > v28/lousa > inferência. Nunca inventar (regra 2).
4. **Sinais de peso:** "[Prof.] disse que cai" ou "pegadinha" → Nível 1, destaque. Divergência listada em "Divergências que mudam a resposta" → tratar como Tipo A obrigatório.

## Passo 4 — Saída padrão (caixa DIRETRIZ × PROVA)
Entregue exatamente neste formato:

> **DIRETRIZ × PROVA — <tema> (<código>)**
> - **Resposta de prova:** … `[Gabarito/Prova <código>]` ou `[Prof.]`
> - **Diretriz atual (<data/ano>):** … `[Diretriz <nome ano>]`
> - **Ponderação (o que marcar e por quê):** 1–2 linhas — qual vale no contexto, e o gatilho que inverteria a resposta (ex.: "muda se o enunciado citar a diretriz 2026").
> - **Pendências:** só se algum dado não estiver nas fontes.

Para Tipo B use o rótulo "Lacuna da v28 (acrescentar)"; para Tipo C, uma linha de nota.

## Regras invioláveis
- Mostrar **as duas versões lado a lado**; nunca escolher em silêncio.
- Não acrescentar dose, corte, valor, classificação ou referência fora do documento-mestre / Fontes.
- Gabarito é **proposto** — diga isso quando citá-lo.
- Para questões brasileiras de SUS, priorizar fonte nacional sobre internacional.

## Exemplo
**Entrada:** "Asma — prova broncodilatadora positiva."
**Saída:**
> **DIRETRIZ × PROVA — Asma, prova BD**
> - **Resposta de prova:** ↑ VEF₁ (ou CVF) ≥ 12% **e** ≥ 200 mL `[Prof.; Gabarito A4]`.
> - **Diretriz atual (2026):** GINA 2026 mantém ≥ 12% e ≥ 200 mL e **rejeita** o critério ERS/ATS 2022 (> 10% do previsto) `[Diretriz GINA 2026]`.
> - **Ponderação:** marque ≥ 12% e ≥ 200 mL. **Muda** só se o enunciado citar a ERS/ATS 2022.
> - **Pendências:** nenhuma.

## Como rodar em lote
Para varrer todas as divergências do projeto: leia a seção "Divergências que
mudam a resposta de prova" de cada verif_1..4 nas Fontes e gere uma caixa por
item, agrupadas por capítulo. Pode ser despachada em paralelo pelo subagent
`ponderador-divergencias`.
