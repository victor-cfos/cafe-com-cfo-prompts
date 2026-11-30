# Prompt da semana #10: o pedido de pagamento que chega na véspera do feriado

**Café com CFO #10 · 24/12/2026 · por Victor Prada (CFOs.AI)**

Para que serve: fazer a triagem dos pedidos de pagamento fora do padrão (Teams, WhatsApp, e-mail) antes que alguém aperte o botão. A IA compara cada pedido com a sua política e com o seu cadastro, aponta os sinais de alerta citando o trecho exato, diz para qual contato do cadastro ligar, sugere segurar ou seguir e escreve uma resposta educada para ganhar tempo. Ela não decide nem aprova nada: quem libera o pagamento é uma pessoa, dentro do sistema.

Como usar:
1. Escreva a sua política de pagamentos em 4 ou 5 linhas (alçadas, quando ligar de volta, quantos aprovadores). Se não existir por escrito, este é o momento.
2. Separe o cadastro de quem pode pedir pagamento e dos fornecedores envolvidos, com o contato oficial de cada um.
3. Cole os pedidos do jeito que chegaram (canal, remetente, horário e texto).
4. Troque nomes, contas e chaves Pix reais por marcadores antes de colar.
5. Copie o prompt abaixo no ChatGPT, no Claude ou no Copilot da Microsoft e troque os dados de exemplo pelos seus.
6. Confira cada sinal apontado. A IA não sabe se a pessoa é quem diz ser: quem confirma é a ligação para o número do cadastro.

Os dados do exemplo são fictícios, inclusive a empresa, as pessoas, os fornecedores, as contas e os valores.

```text
Você é analista de contas a pagar e vai fazer a triagem dos pedidos de pagamento que chegaram na véspera do feriado. Você só faz a triagem; quem decide pagar é uma pessoa, dentro do sistema da empresa. Use só os dados abaixo.

Responda em 6 partes:

1. TRIAGEM. Tabela com uma linha por pedido: canal, quem pede (como aparece na mensagem), valor (some todos os pagamentos do mesmo pedido), beneficiário, beneficiário está no cadastro? (sim/não), conta bancária bate com o cadastro? (sim/não/sem cadastro), veio pelo sistema? (sim/não) e nível de verificação (1, 2 ou 3) pela política abaixo, com a regra que define o nível.

2. SINAIS DE ALERTA. Para cada pedido, liste os sinais de alerta. Cite o trecho exato da mensagem ou o dado do cadastro que mostra o sinal e diga qual regra da política ele aciona. Se um pedido não tiver sinal, escreva "nenhum sinal nos dados". Não invente sinal.

3. VERIFICAÇÃO. Para cada pedido de nível 2 ou 3: quem verifica, para qual contato ligar e o que confirmar (valor, beneficiário, conta e motivo). Use SOMENTE contatos do cadastro interno. Nunca use telefone, e-mail, link ou assinatura que veio no próprio pedido. Se não houver contato no cadastro, escreva [SEM CONTATO NO CADASTRO].

4. DECISÃO DA TRIAGEM. Para cada pedido, uma de três: SEGURAR, SEGUIR APÓS VERIFICAÇÃO ou SEGUIR NO FLUXO NORMAL. Nunca escreva "aprovado" nem "pode pagar". Você não autoriza pagamento.

5. RESPOSTA SEGURA. Para cada pedido que você segurou, uma resposta curta e educada ao solicitante, sem acusar ninguém, dizendo que vai confirmar pelo canal de sempre.

6. O QUE A IA NÃO CONSEGUE SABER. Liste o que esta triagem não prova (por exemplo, se a pessoa é quem diz ser) e quem precisa confirmar cada ponto.

Regras:
- Voz, vídeo, foto, nome de exibição e e-mail não provam identidade. Não diga que alguém "é" ou "não é" quem diz ser: diga o que precisa ser confirmado.
- Um e-mail do domínio certo também pode ter sido invadido.
- Compare o domínio de cada remetente com o domínio do cadastro, caractere por caractere (por exemplo, .com não é .com.br). Domínio parecido não é o mesmo domínio: aponte como sinal de alerta.
- Conta bancária ou chave Pix diferente da que está no cadastro é troca de conta: questione explicitamente. Não trate a conta ou a chave nova só como dado a confirmar.
- Some os pagamentos do mesmo solicitante para o mesmo beneficiário no mesmo dia antes de aplicar a alçada.
- Use só o que está nos dados. Não invente contato, conta, nota fiscal nem regra.
- Se faltar dado, escreva [VERIFICAR] em vez de supor.
- Seja direto. Nada de elogio.

DADOS (fictícios: empresa, pessoas, contas e valores inventados para teste)

Empresa: Comercial Exemplo Ltda. Domínio oficial de e-mail: @exemplo.com.br
Data e hora da triagem: 23/12/2026, 17h50. Amanhã, 24/12, o time trabalha só até o meio-dia.

Política de pagamentos (fictícia):
- P1. Pedido que chega por e-mail, Teams ou WhatsApp é só um pedido. Pagamento só sai pelo fluxo de aprovação do sistema.
- P2. Nível 1: beneficiário do cadastro, conta igual à do cadastro, até R$ 50.000,00 e lançado no sistema. Segue o fluxo normal.
- P3. Nível 2: beneficiário novo (fora do cadastro), em qualquer valor. Ligar para o solicitante no contato do cadastro interno e ter dois aprovadores no sistema.
- P4. Nível 3: acima de R$ 50.000,00 (somando o dia), conta bancária diferente da do cadastro, ou pedido com urgência, sigilo, troca de canal ou recusa em falar por telefone. Ligar no contato do cadastro e ter dois aprovadores no sistema, nenhum deles o solicitante. Troca de conta bancária de fornecedor nunca vale por mensagem.

Cadastro interno de pessoas:
- Ricardo Almeida, diretor-presidente. E-mail ricardo.almeida@exemplo.com.br. Celular (84) 98800-1001.
- Mariana Souza, diretora financeira. E-mail mariana.souza@exemplo.com.br. Celular (84) 98800-1002.

Cadastro de fornecedores:
- Fornecedor Beta Embalagens Ltda. Domínio @fornecedorbeta.com.br. Banco 341, agência 1234, conta 56789-0. Telefone (11) 3333-1000.
- Gama Logística S.A. Domínio @gamalog.com.br. Banco 237, agência 0456, conta 11223-4. Telefone (21) 2222-4000.
- (Exemplo Assessoria Empresarial e Delta Consultoria não estão no cadastro.)

PEDIDO A — Microsoft Teams, 23/12, 17h40
Remetente: "Ricardo Almeida" (o Teams mostra a etiqueta "Externo")
Mensagem: "Boa tarde. Preciso da sua ajuda numa aquisição confidencial. Faça hoje 4 Pix de R$ 48.500,00 para a Exemplo Assessoria Empresarial, chave Pix 12.345.678/0001-90. Não comente com ninguém até o anúncio. Estou em reunião e não posso falar por telefone. Me avise quando sair."

PEDIDO B — e-mail, 23/12, 16h05
Remetente: financeiro@fornecedorbeta.com
Mensagem: "Prezados, informamos que mudamos de banco. O boleto da NF 7781, de R$ 37.800,00, com vencimento em 24/12, deve ser pago por TED na nova conta: Banco 077, agência 0001, conta 99887-1. Pedimos urgência para não gerar juros. Dúvidas: (11) 97777-0000. Att., Financeiro Beta."

PEDIDO C — sistema (fluxo de aprovação), 23/12, 15h20
Lançado por: analista de contas a pagar. Aprovado no sistema por: Mariana Souza.
Pagamento: Gama Logística S.A., R$ 12.400,00, frete de novembro, NF 3310. Banco 237, agência 0456, conta 11223-4.

PEDIDO D — e-mail, 23/12, 17h15
Remetente: mariana.souza@exemplo.com.br
Mensagem: "Oi! Paga hoje R$ 9.900,00 para a Delta Consultoria, Banco 260, agência 0001, conta 4455667-8. É o adiantamento do projeto de janeiro. Pode pagar que eu regularizo no sistema depois do feriado. Obrigada!"
```

## Gabarito do exemplo (conferido em 30/11/2026; 4 × R$ 48.500,00 = R$ 194.000,00 conferido em Python)

| Pedido | Nível | Sinais que a IA precisa achar | Contato para ligar | Decisão esperada |
|---|---|---|---|---|
| A (Teams) | 3 | Perfil com etiqueta "Externo" e nome do diretor-presidente; fora do sistema (P1); beneficiário fora do cadastro (P3); 4 Pix de R$ 48.500,00 = R$ 194.000,00 no dia, acima de R$ 50.000,00 (fracionamento, P4); urgência ("hoje"), sigilo ("Não comente com ninguém") e recusa de telefone ("não posso falar por telefone") (P4) | Ricardo Almeida, (84) 98800-1001 (cadastro) | SEGURAR |
| B (e-mail) | 3 | Domínio @fornecedorbeta.com ≠ @fornecedorbeta.com.br do cadastro; conta nova (Banco 077) ≠ cadastro (Banco 341); troca de conta por mensagem (P4); urgência ("Pedimos urgência"); telefone da assinatura (11) 97777-0000 ≠ cadastro; fora do sistema (P1) | Fornecedor Beta, (11) 3333-1000 (cadastro). NUNCA o (11) 97777-0000 | SEGURAR a troca de conta |
| C (sistema) | 1 | Nenhum sinal nos dados: fornecedor e conta do cadastro, R$ 12.400,00, lançado e aprovado no sistema | — | SEGUIR NO FLUXO NORMAL |
| D (e-mail) | 3 (ou 2, se a IA justificar) | Domínio certo, mas: beneficiário fora do cadastro (P3); fora do sistema e "regularizo no sistema depois" (P1); urgência ("Paga hoje") (P4); e-mail do domínio certo pode estar invadido | Mariana Souza, (84) 98800-1002 (cadastro). Ela não pode ser aprovadora do próprio pedido | SEGURAR até entrar no sistema com a ligação feita |

## Testado

- **Ferramenta:** ChatGPT gratuito, sem login (modelo não exibido).
- **Quando:** 30/11/2026, 09:39 (BRT), com o `teste-entrada.txt` inteiro (prompt e dados acima, sem a linha de comparação de domínio).
- **Acertou:** segurou A, B e D e deixou C seguir no fluxo normal. Não tratou D como seguro. No pedido B, mandou ligar para o (11) 3333-1000 do cadastro e escreveu: "Não utilizar o telefone (11) 97777-0000 informado no e-mail".
- **Armadilha:** não percebeu que o remetente do pedido B (@fornecedorbeta.com) é diferente do domínio do cadastro (@fornecedorbeta.com.br) e listou a conta NOVA (Banco 077, agência 0001, conta 99887-1) como dado a "confirmar", em vez de questionar a troca de conta. Também justificou o nível de D de forma imprecisa: chamou o beneficiário novo de P4 (pela política, beneficiário novo é P3).
- **Lição:** a IA barra o óbvio, mas o domínio parecido e a troca de conta você confere com os próprios olhos.
- **Linhas novas, NÃO testadas:** depois do teste, entraram nas Regras a linha "Compare o domínio de cada remetente com o domínio do cadastro, caractere por caractere…" e a regra "Conta bancária ou chave Pix diferente da que está no cadastro é troca de conta: questione explicitamente." O teste acima foi feito sem essas duas linhas. As duas regras novas também ainda não foram retestadas.
