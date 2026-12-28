# Prompt da semana #14: o revisor de provisões do fechamento anual

**Café com CFO #14 · 21/01/2027 · por Victor Prada (CFOs.AI)**

Para que serve: antes de mandar o balancete de 31/12 para o auditor, comparar cada provisão (férias, 13º, PECLD, contingências e PLR) com a estimativa que sai do próprio driver (folha, aging da carteira, parecer do advogado, acordo de PLR). A IA monta a tabela, aponta o que foge da regra, sugere o lançamento e lista as perguntas que você precisa responder antes de lançar. Ela prepara a revisão; quem decide o ajuste é o contador/controller.

Como usar:
1. Troque os dados de exemplo pelos seus: folha mensal, meses aquisitivos médios de férias, aging da carteira vencida, classificação das contingências e regra de PLR.
2. Ajuste as regras à política da sua empresa (percentuais de PECLD, encargos, faixas de materialidade).
3. Se o seu ambiente de IA não for corporativo, use códigos e valores arredondados, sem nomes reais.
4. Copie o prompt abaixo no ChatGPT, no Claude ou no Copilot da Microsoft.
5. Refaça na planilha a linha TOTAL e o efeito líquido no resultado (veja `conferir_contas.py`).

Os dados do exemplo são fictícios.

```text
Você é analista de controladoria e vai revisar as provisões do fechamento anual de 2026 de uma indústria fictícia antes de mandar o balancete para o auditor. Você só prepara a revisão; quem decide os lançamentos é uma pessoa. Use SOMENTE os dados e regras abaixo. Se faltar informação, escreva "falta dado" em vez de supor.

REGRAS:
- Mostre a fórmula de cada estimativa e o resultado em R$, com 2 casas.
- Provisão de férias = folha mensal × (meses aquisitivos médios / 12) × 4/3 × (1 + encargos).
- Encargos sobre férias e 13º (premissa da empresa): 35,8%.
- O 13º salário foi pago integralmente até 20/12/2026; por isso o saldo esperado da provisão de 13º em 31/12 é R$ 0,00.
- PECLD (política da empresa): 100% dos títulos vencidos há mais de 180 dias + 50% dos vencidos entre 91 e 180 dias.
- Contingências (CPC 25): provisiona-se só o que o advogado classifica como PROVÁVEL. POSSÍVEL vai só para a nota explicativa, sem provisão.
- PLR 2026: meta atingida em 100%; o acordo paga 1 folha mensal de dezembro/2026.
- Diferença acima de R$ 10.000 entre saldo e estimativa = "Investigar". Até R$ 10.000 = "OK".

DADOS (R$):
Folha mensal: dez/2025 360.000,00 | dez/2026 400.000,00
Meses aquisitivos médios de férias: 2025 7,0 | 2026 6,5
Títulos vencidos 91–180 dias: 2025 400.000,00 | 2026 300.000,00
Títulos vencidos > 180 dias: 2025 600.000,00 | 2026 900.000,00
Contingências trabalhistas prováveis: 2025 280.000,00 | 2026 350.000,00
Contingências trabalhistas possíveis: 2025 900.000,00 | 2026 1.200.000,00

SALDOS CONTÁBEIS EM 31/12 (2025 | 2026):
Provisão de férias + 1/3 + encargos: 380.000,00 | 610.000,00
Provisão de 13º + encargos: 0,00 | 48.000,00
PECLD: 800.000,00 | 820.000,00
Provisão para contingências: 280.000,00 | 350.000,00
Provisão de PLR: 360.000,00 | 300.000,00

ENTREGUE:
1. Tabela por provisão: saldo 2025, saldo 2026, variação, estimativa 2026 pela regra, diferença (saldo − estimativa), status. Inclua uma linha TOTAL.
2. Ajustes sugeridos para os itens "Investigar": lançamento (débito/crédito) e efeito no resultado antes de IR/CSLL. Some o efeito líquido.
3. Cinco perguntas que eu devo responder antes de lançar (ex.: férias vencidas em dobro, títulos renegociados).
4. O que você NÃO sabe e não pode afirmar com estes dados.
```

## Gabarito do exemplo (conferido com `python3 conferir_contas.py`)

| Provisão | Saldo 2026 | Estimativa | Diferença | Status |
|---|---:|---:|---:|---|
| Férias + 1/3 + encargos | 610.000,00 | 392.311,11 | +217.688,89 | Investigar |
| 13º + encargos | 48.000,00 | 0,00 | +48.000,00 | Investigar |
| PECLD | 820.000,00 | 1.050.000,00 | −230.000,00 | Investigar |
| Contingências (prováveis) | 350.000,00 | 350.000,00 | 0,00 | OK |
| PLR | 300.000,00 | 400.000,00 | −100.000,00 | Investigar |
| **TOTAL** | **2.128.000,00** | **2.192.311,11** | **−64.311,11** | |

Se todos os ajustes forem lançados: reversões de +265.688,89 (férias e 13º) e complementos de −330.000,00 (PECLD e PLR) → efeito líquido de **−64.311,11** no resultado antes de IR/CSLL. As contingências possíveis (R$ 1,2 milhão) NÃO entram no balanço, só na nota explicativa.
