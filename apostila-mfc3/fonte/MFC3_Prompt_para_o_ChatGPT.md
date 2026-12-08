# Prompt para o ChatGPT — montagem da apostila MFC 3

Anexe estes arquivos na mesma mensagem:
1. MFC3 Documento-mestre da revisao.md (obrigatório; é a fonte única do conteúdo).
2. MFC3 Fontes da conferencia.md (anexo de fontes e links).
3. APOSTILA_MFC3_completa_v28.pdf (opcional, só para consulta pontual).

Cole o texto abaixo, a partir da linha "INÍCIO DO PROMPT":

---
INÍCIO DO PROMPT

Você vai montar, em português do Brasil, uma apostila de revisão de prova em PDF para um estudante do 10º semestre de Medicina (disciplina Medicina de Família e Comunidade 3, USCS). Use o máximo de raciocínio e capricho visual. A prova é em breve, e o material precisa ser fiel, enxuto e muito didático.

## Regras invioláveis
1. A fonte única de conteúdo é o arquivo "MFC3 Documento-mestre da revisao.md". Ele já passou por análise das provas anteriores e por conferência científica contra as diretrizes mais recentes (08/12/2026).
2. NÃO acrescente doses, cortes, valores, classificações nem referências que não estejam no documento-mestre. Não "atualize" nada por conta própria. Se achar que falta algo, escreva "pendente" no lugar e liste no relatório final.
3. Quando o documento-mestre marcar "DIRETRIZ × PROVA", mostre as duas versões lado a lado. Não escolha uma em silêncio.
4. O gabarito é PROPOSTO: escreva isso no gabarito.
5. NÃO use imagens de livros nem ilustrações que imitem figuras de livros, e não gere ilustrações com IA. Os recursos visuais são os 21 fluxogramas e as tabelas descritos no documento, todos com a legenda "Elaboração própria. Fontes: …".
6. Siga exatamente a identidade visual da seção 1, o molde de capítulo da seção 3 e o orçamento de páginas da seção 2. Teto absoluto: 85 páginas. Corpo de texto 12 pt, nada abaixo de 10 pt.

## Como fazer (etapas com checkpoint)

### Etapa 1 — Leitura e plano (responda antes de produzir)
- Leia o documento-mestre inteiro.
- Confirme em uma lista curta: capítulos, número de fluxogramas (21), partes fixas e orçamento de páginas.
- Diga qual ferramenta vai usar para gerar o PDF. Recomendado: HTML + CSS (paged media) convertido com WeasyPrint, ou ReportLab, no seu ambiente Python. Os fluxogramas devem ser desenhados como diagramas vetoriais: SVG/HTML com caixas e setas, ou Graphviz.
- Aponte qualquer ambiguidade do documento. Não invente para resolver.

### Etapa 2 — Amostra para aprovação (pare e espere minha resposta)
Produza um PDF de amostra com:
- a capa;
- o sumário com "Como estudar";
- o Capítulo 1 (Asma) completo, com os Fluxogramas 1-1 e 1-2;
- a página de divergências.
Antes de me mostrar, renderize cada página como imagem e confira: margens de 1,3 cm, rodapé, fontes, cores do marca-texto (≤ 20% da página), caixas, legibilidade dos fluxogramas (≥ 10 pt, sem quebrar entre páginas) e páginas sem grandes áreas vazias.
Envie o PDF da amostra e PARE. Só continue depois que eu aprovar ou pedir ajustes.

### Etapa 3 — Montagem completa
- Monte todos os 15 capítulos e as partes fixas, na ordem do documento.
- Use o mesmo molde em cada capítulo:
  - abertura com número grande, ★, "Neste capítulo" e "Cai assim";
  - fluxograma principal;
  - conteúdo do Nível 1 com caixas ALTO RENDIMENTO EM PROVA;
  - Nível 2 enxuto;
  - DIRETRIZ × PROVA;
  - caso que caiu;
  - pegadinhas, mnemônico e autoteste, com as respostas no pé da última página do capítulo.
- Desenhe os fluxogramas a partir das especificações em texto do documento:
  - início em azul-marinho com texto branco;
  - perguntas em amarelo #FFF3B0;
  - condutas em verde #D9F2D9;
  - alertas e encaminhamentos urgentes em vermelho #FFD6D6;
  - setas com rótulos curtos (SIM/NÃO, faixas);
  - largura da coluna, sem quebrar entre páginas.
- Tabelas com cabeçalho em cor sólida escura (#0B2A55) e texto branco.
- Gere o sumário com os números de página reais. Faça duas passadas, se necessário.

### Etapa 4 — Passada de arte e embelezamento
Revise página a página, renderizada como imagem, e melhore:
- hierarquia visual;
- espaçamento consistente;
- alinhamento das caixas;
- equilíbrio de cor;
- quebras de página: título nunca sozinho no pé da página, tabela não cortada no meio sem repetir o cabeçalho;
- páginas quase vazias: reorganize, sem cortar conteúdo do Nível 1;
- consistência dos fluxogramas.
Não mude conteúdo nesta etapa.

### Etapa 5 — Conferência final (seção 10 do documento-mestre)
Faça a checagem item a item e só então entregue:
- total de páginas ≤ 85;
- rodapé `RENATO MORETTI · T1 USCS · MFC 3` + número da página em todas as páginas menos a capa;
- 21 fluxogramas;
- 29 divergências na página de divergências e nos capítulos;
- gabarito das 51 questões;
- simulado;
- glossário;
- nenhuma fonte abaixo de 10 pt;
- siglas por extenso na primeira menção de cada capítulo.
Confira por amostragem 15 doses e cortes do PDF contra o documento-mestre e diga quais conferiu.

### Entrega
- O arquivo "MFC3 Revisao de prova.pdf".
- Um relatório curto:
  - número de páginas;
  - o que foi cortado por falta de espaço (só Nível 2);
  - itens "pendentes";
  - qualquer ponto em que você teve dúvida sobre o documento-mestre.

Comece pela Etapa 1.

FIM DO PROMPT
---

## Dicas de uso
- Se o ChatGPT perder o fio em conversa longa, mande: "Releia o documento-mestre, seções 1 a 3, e continue da Etapa X, capítulo Y."
- Se ele inventar dose ou corte, responda: "Regra 2: use só o documento-mestre. Corrija e liste o item como pendente."
- Para ajustes de arte depois, peça só a Etapa 4 sobre as páginas indicadas.
