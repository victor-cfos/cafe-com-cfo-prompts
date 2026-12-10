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
