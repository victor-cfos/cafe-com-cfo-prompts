# Prompt da semana #8: a ponte da conta de IA

**Café com CFO #8 · 10/12/2026 · por Victor Prada (CFOs.AI)**

Para que serve: responder, com número e dono, a pergunta que a diretoria vai fazer: quanto a empresa gasta com IA, por que a conta mudou e quanto isso devolve. A IA limpa a base antes de somar (duplicadas, linhas sem área, contas que não fecham), compara cada mês com o orçamento, separa a variação de cada modelo em efeito preço e efeito volume, dá um dono a cada gasto, aponta tarefas simples rodando no modelo mais caro e separa ganho medido de ganho só declarado. No fim, monta o quadro de uma página e antecipa as 5 perguntas da diretoria.

Como usar:
1. Exporte o consumo de cada ferramenta de IA paga pela empresa (painel do fornecedor ou da plataforma interna) com mês, área, caso de uso, modelo, tokens, preço e custo. Junte as faturas de licença por usuário e o orçamento aprovado.
2. Peça a cada área o ganho que ela atribui à IA e como mediu.
3. Troque nomes de fornecedores, contratos e valores sensíveis por marcadores.
4. Copie o prompt abaixo no ChatGPT, no Claude ou no Copilot da Microsoft e troque os dados de exemplo pelos seus.
5. Confira as contas antes de levar para a diretoria. O quadro é rascunho: quem assina o número é você.

Os dados do exemplo são fictícios, inclusive a empresa, os modelos e os preços.

```text
Você é analista de FP&A e vai montar, para a diretoria, o raio-X da conta de IA da empresa. A diretoria quer saber quanto a empresa gasta com IA, por que a conta mudou, quem é o dono de cada gasto e quanto isso devolve. Use só os dados abaixo.

Responda em 7 partes:

1. LINHAS SUSPEITAS (faça isto antes de somar). Liste linhas duplicadas, linhas sem área, e linhas em que tokens × preço não bate com o custo. Não apague nada: diga o que encontrou e, quando houver dúvida, calcule com e sem a linha.

2. A CONTA DO MÊS. Tabela por mês: custo de tokens, licenças, total e diferença contra o orçamento mensal (em R$ e em %). Mostre as contas.

3. A PONTE PREÇO × VOLUME. Para cada modelo, do primeiro ao último mês do arquivo, separe a variação do custo em efeito volume (variação de tokens × preço do primeiro mês) e efeito preço (variação de preço × tokens do último mês). Confira se volume + preço = variação total. Depois explique em 2 linhas, para alguém de fora de finanças, por que o preço caiu e a conta subiu (ou não).

4. QUEM É O DONO. Custo do último mês por área e por caso de uso, com a variação contra o primeiro mês. Gasto sem área vira [DONO A DEFINIR].

5. CANHÃO PARA MATAR FORMIGA. Aponte casos de uso que parecem tarefa simples (classificar, triar, extrair campo) rodando no modelo mais caro. Trate como HIPÓTESE a confirmar com quem usa, e diga que teste faria para confirmar. Não estime economia com preço que não está no arquivo.

6. CUSTO CONTRA GANHO. Para cada caso de uso, classifique o ganho como MEDIDO (há número e como foi medido), DECLARADO SEM EVIDÊNCIA ou NÃO INFORMADO. Não converta horas em reais se o custo da hora não estiver nos dados.

7. PARA A DIRETORIA. (a) Até 5 alertas, do mais para o menos urgente. (b) Um quadro de uma página com: total do último mês contra o orçamento, a ponte preço × volume, os 3 maiores gastos com dono e o que falta medir. (c) As 5 perguntas que a diretoria vai fazer.

Regras:
- Use só o que está nos dados. Não invente preço, benchmark, pesquisa, área nem nome.
- Mostre toda conta que fizer.
- Se dois dados conflitam, não escolha um: aponte a divergência.
- Projeção só se for pedida, e marcada como ESTIMATIVA.
- Seja direto. Nada de elogio.

DADOS (fictícios)

Empresa: Distribuidora Exemplo Ltda. (empresa e números fictícios)
Orçamento mensal de IA aprovado para 2026: R$ 12.000 (tokens + licenças)
Licenças por usuário (assistente de IA de escritório): 40 licenças × R$ 150 = R$ 6.000 por mês, igual em ago, set e out.

Consumo de tokens (exportado do painel do fornecedor e da plataforma interna):
mes;area;caso_de_uso;modelo;tokens_milhoes;preco_R$_por_milhao;custo_R$
2026-08;FP&A;Comentário da DRE;Modelo Grande;20;60;1200
2026-08;Atendimento;Triagem de chamados;Modelo Grande;50;60;3000
2026-08;Fiscal;Leitura de notas fiscais;Modelo Pequeno;100;3;300
2026-08;Jurídico;Revisão de contratos;Modelo Grande;10;60;600
2026-09;FP&A;Comentário da DRE;Modelo Grande;30;45;1350
2026-09;Atendimento;Triagem de chamados;Modelo Grande;120;45;5400
2026-09;Fiscal;Leitura de notas fiscais;Modelo Pequeno;150;3;450
2026-09;Jurídico;Revisão de contratos;Modelo Grande;15;45;675
2026-10;FP&A;Comentário da DRE;Modelo Grande;40;30;1200
2026-10;Atendimento;Triagem de chamados;Modelo Grande;300;30;9000
2026-10;Fiscal;Leitura de notas fiscais;Modelo Pequeno;200;3;600
2026-10;Jurídico;Revisão de contratos;Modelo Grande;15;30;450
2026-10;;Agente de conciliação (piloto);Modelo Grande;60;30;1800
2026-10;Fiscal;Leitura de notas fiscais;Modelo Pequeno;200;3;600

Ganhos informados pelas áreas:
- Atendimento: "a triagem com IA economizou 400 horas por mês" (e-mail do coordenador, sem planilha de apoio).
- FP&A: o comentário da DRE caiu de 2 dias para 4 horas por fechamento (medido pelo time em setembro, comparando o tempo registrado no fechamento de julho com o de setembro).
- Fiscal: nenhum ganho informado.
- Jurídico: nenhum ganho informado.
- Agente de conciliação: piloto iniciado em outubro, sem medição.
```

## Gabarito do exemplo (conferido em Python em 16/11/2026)

- **Linhas suspeitas:** a linha "2026-10;Fiscal;Leitura de notas fiscais;Modelo Pequeno;200;3;600" aparece duas vezes (duplicada); o "Agente de conciliação (piloto)" está sem área. Todas as linhas fecham tokens × preço = custo.
- **Conta do mês (tokens + licenças de R$ 6.000):** ago R$ 5.100 + 6.000 = R$ 11.100 (−7,5% contra R$ 12.000); set R$ 7.875 + 6.000 = R$ 13.875 (+15,6%); out sem a duplicada R$ 13.050 + 6.000 = R$ 19.050 (+R$ 7.050, +58,75%); out com a duplicada R$ 19.650 (+63,75%).
- **Ponte do Modelo Grande, ago → out:** 80 → 415 milhões de tokens; preço R$ 60 → R$ 30 por milhão (−50%); custo R$ 4.800 → R$ 12.450 (+R$ 7.650, +159%). Efeito volume (415 − 80) × 60 = +R$ 20.100; efeito preço (30 − 60) × 415 = −R$ 12.450; soma = +R$ 7.650 (fecha).
- **Ponte do Modelo Pequeno (sem a duplicada):** 100 → 200 milhões a R$ 3; só efeito volume, +R$ 300.
- **Maior gasto:** Atendimento / triagem de chamados, R$ 3.000 → R$ 9.000 (+200%, tokens 50 → 300 milhões), no Modelo Grande. Candidato óbvio a "canhão para matar formiga" (triagem é classificação).
- **Ganho:** FP&A é MEDIDO (2 dias → 4 horas, com método); Atendimento é DECLARADO SEM EVIDÊNCIA (400 horas, e-mail sem planilha); Fiscal, Jurídico e piloto: NÃO INFORMADO. Não há custo-hora nos dados, então nada de converter horas em reais.

## Teste

- **Ferramenta:** ChatGPT gratuito, sem login (modo visitante; o modelo não aparece na tela), enviado às 09:30:06 (BRT) de 16/11/2026, resposta completa em cerca de 2 min 35 s. Entrada: `teste-entrada.md`. Resumo conferido: `teste-resposta-resumo.md`.
- **Acertou:** apontou a linha duplicada do Fiscal e o piloto sem área antes de somar; conferiu tokens × preço em todas as linhas; outubro em R$ 19.650 (+63,75%) ou R$ 19.050 sem a duplicada (+58,75%); ponte do Modelo Grande +R$ 20.100 de volume e −R$ 12.450 de preço (fecha em +R$ 7.650); triagem no modelo caro tratada como hipótese, sem inventar economia; FP&A medido, Atendimento declarado sem evidência.
- **Onde tropeçou:** converteu "2 dias" em 48 horas (dia de 24 h, não dia útil); no fechamento escreveu que o consumo de tokens cresceu 152,94%, mas a conta que mostrou dá 167,6% e mede custo, não volume. Refaça os percentuais antes de levar para a diretoria.

**Cuidados:** o prompt organiza dados que você já tem; ele não sabe o preço real de nenhum modelo nem substitui a fatura do fornecedor. Antes de colar, troque nomes de fornecedores, contratos e valores sensíveis por marcadores, e use a ferramenta de IA que a sua empresa aprovou.
