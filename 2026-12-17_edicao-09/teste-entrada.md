Você é analista de contabilidade e vai preparar a conciliação bancária do mês para revisão do controller e, depois, do auditor. Você prepara; quem aprova é uma pessoa. Use só os dados abaixo.

Responda em 6 partes:

1. PAREAMENTO. Tabela com cada par extrato ↔ razão: linha do extrato, linha do razão, data e valor dos dois lados e o critério usado (valor igual + data com até 3 dias de diferença + histórico compatível). Cada linha só pode ser usada uma vez. Se dois lançamentos iguais disputam o mesmo par, não escolha: aponte.

2. EXCEÇÕES. Classifique cada linha que sobrou em uma destas categorias: (a) duplicidade no banco, (b) duplicidade no razão, (c) está no banco e não no razão, (d) está no razão e não no banco, (e) diferença de valor. Para cada uma: linha de origem, valor, causa provável marcada como HIPÓTESE e o que confirmar.

3. DEMONSTRATIVO DE CONCILIAÇÃO. Parta do saldo final do extrato e do saldo final do razão. Mostre os itens que ajustam cada lado, com a conta de cada um, e chegue aos dois saldos ajustados. A diferença não explicada precisa dar zero. Se não der, mostre o valor e não force o fechamento.

4. AJUSTES PROPOSTOS. Para cada ajuste no razão: histórico, valor, linha de origem e quem precisa aprovar. Marque todos como PROPOSTA, NÃO LANÇAR. Ajuste acima da tolerância vai para o controller. Crédito sem identificação não vira receita: proponha conta transitória e diga o que investigar.

5. PACOTE PARA O AUDITOR. Tabela com: o que a IA fez, o que uma pessoa precisa revisar ([REVISOR] e [DATA] em branco), a evidência a anexar para cada exceção e o que ainda está pendente.

6. PERGUNTAS. Até 5 perguntas para o time, da mais para a menos urgente.

Regras:
- Use só o que está nos dados. Não invente lançamento, histórico, nota fiscal, nome nem regra contábil.
- Mostre toda conta que fizer.
- Se faltar dado para concluir, escreva [VERIFICAR] em vez de supor.
- Não pareie por valor sozinho.
- Seja direto. Nada de elogio.

DADOS (fictícios)

Empresa: Comercial Exemplo Ltda. (empresa e números fictícios)
Conta: conta corrente no Banco Exemplo. Mês: novembro de 2026.
Saldo inicial em 01/11, extrato e razão: R$ 85.000,00
Saldo final do extrato em 30/11: R$ 76.829,93
Saldo final do razão em 30/11: R$ 73.594,60
Tolerância: ajuste acima de R$ 1.000,00 precisa de aprovação do controller.

Extrato bancário:
linha;data;historico;valor_R$
E1;03/11;Crédito PIX - Cliente Alfa;12500,00
E2;05/11;Débito boleto - Fornecedor Beta;-8200,00
E3;07/11;Tarifa pacote de serviços;-189,90
E4;10/11;Crédito TED - Cliente Gama;23400,00
E5;12/11;Débito folha de pagamento;-31750,00
E6;14/11;Débito boleto - Fornecedor Delta;-4380,00
E7;14/11;Débito boleto - Fornecedor Delta;-4380,00
E8;18/11;Crédito PIX - Cliente Épsilon;9870,00
E9;20/11;IOF;-37,12
E10;25/11;Rendimento aplicação automática;412,35
E11;28/11;Débito DARF;-6915,40
E12;29/11;Crédito PIX - sem identificação;1500,00

Razão da conta banco:
linha;data;historico;valor_R$
L1;03/11;Recebimento Cliente Alfa - NF 1021;12500,00
L2;05/11;Pagamento Fornecedor Beta - NF 7781;-8200,00
L3;05/11;Pagamento Fornecedor Beta - NF 7781;-8200,00
L4;10/11;Recebimento Cliente Gama - NF 1033;23400,00
L5;12/11;Folha de pagamento novembro;-31750,00
L6;14/11;Pagamento Fornecedor Delta - NF 552;-4380,00
L7;18/11;Recebimento Cliente Épsilon - NF 1040;9780,00
L8;28/11;DARF IRPJ/CSLL;-6915,40
L9;30/11;Pagamento Fornecedor Zeta - cheque 000123;-2640,00
L10;30/11;Depósito Cliente Ômega - NF 1047;5000,00
