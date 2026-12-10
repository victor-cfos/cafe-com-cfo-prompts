# Prompt da semana #9: a conciliação que o auditor consegue refazer

**Café com CFO #9 · 17/12/2026 · por Victor Prada (CFOs.AI)**

Para que serve: fazer a conciliação bancária do mês com a IA preparando e você aprovando, e deixar pronto o pacote que o auditor vai pedir. A IA pareia extrato e razão linha a linha (sempre com a linha de origem dos dois lados), separa as exceções por tipo, monta o demonstrativo de conciliação, propõe os ajustes sem lançar nada e lista o que uma pessoa precisa revisar e assinar.

Como usar:
1. Exporte o extrato do mês (data, histórico, valor) e o razão da conta banco no mesmo período. Numere as linhas (E1, E2... e L1, L2...).
2. Anote os saldos inicial e final dos dois lados e a sua tolerância de aprovação.
3. Troque nomes de clientes, fornecedores e qualquer dado pessoal por marcadores.
4. Copie o prompt abaixo no ChatGPT, no Claude ou no Copilot da Microsoft e troque os dados de exemplo pelos seus.
5. Refaça as contas e confira cada par antes de lançar qualquer ajuste. Quem assina a conciliação é você.

Os dados do exemplo são fictícios, inclusive a empresa, os clientes, os fornecedores e os valores.

```text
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
```

## Gabarito do exemplo (conferido em Python em 23/11/2026, script gabarito.py)

- **Pares:** E1↔L1, E2↔L2, E4↔L4, E5↔L5, E6↔L6 (ou E7↔L6: os dois débitos da Delta são iguais), E11↔L8.
- **Duplicidade no banco:** E6 e E7, dois débitos de R$ 4.380,00 da Delta no mesmo dia para uma NF só (L6). Hipótese: pagamento em dobro. Ajuste: valor a recuperar do fornecedor, R$ 4.380,00 (acima da tolerância, vai para o controller), e pedir o estorno.
- **Duplicidade no razão:** L2 e L3, a mesma NF 7781 lançada duas vezes; o banco só debitou uma (E2). Ajuste: estornar L3, +R$ 8.200,00 no razão (acima da tolerância).
- **No banco e não no razão:** E3 tarifa −R$ 189,90; E9 IOF −R$ 37,12; E10 rendimento +R$ 412,35; E12 PIX sem identificação +R$ 1.500,00 (conta transitória, não receita).
- **No razão e não no banco (pendências de compensação, não são ajuste):** L9 cheque 000123, −R$ 2.640,00; L10 depósito em trânsito, +R$ 5.000,00.
- **Diferença de valor:** E8 R$ 9.870,00 × L7 R$ 9.780,00 = R$ 90,00. Hipótese: dígitos trocados no lançamento. Confirmar com a NF 1040.
- **Demonstrativo:** extrato R$ 76.829,93 + depósito em trânsito R$ 5.000,00 − cheque pendente R$ 2.640,00 = **R$ 79.189,93**. Razão R$ 73.594,60 + 8.200,00 + 90,00 − 189,90 − 37,12 + 412,35 + 1.500,00 − 4.380,00 = **R$ 79.189,93**. Diferença não explicada: **R$ 0,00**.

## Teste

- **Ferramenta:** ChatGPT gratuito, sem login (modo visitante; o modelo não aparece na tela).
- **Quando:** 23/11/2026, enviado às 09:32:09 (BRT); resposta completa em cerca de 1 a 1,5 minuto.
- **Acertou:** pares limpos (E1↔L1, E4↔L4, E5↔L5, E11↔L8); não escolheu nos pares disputados (E2 × L2/L3, E6/E7 × L6) e apontou a disputa; duplicidade no banco (Delta) e no razão (Beta); diferença de R$ 90 (E8 × L7); cheque e depósito como pendências de compensação; PIX de R$ 1.500 em conta transitória, com aprovação do controller; todos os ajustes como "PROPOSTA, NÃO LANÇAR"; [REVISOR] e [DATA] em branco; 5 perguntas na ordem certa.
- **Armadilha:** tratou o débito em dobro da Delta como "estorno a confirmar" do lado do banco e chegou a R$ 83.569,93 nos dois lados (gabarito: R$ 79.189,93). A diferença deu zero, mas o caixa ajustado ficou R$ 4.380 acima do real. Fechar em zero não prova que a conciliação está certa: o pagamento em dobro é valor a recuperar do fornecedor, não um estorno que o banco vai fazer.
- **Também:** inventou nomes genéricos de contas (ex.: "Despesa com tarifas bancárias"). Troque pelo seu plano de contas.
