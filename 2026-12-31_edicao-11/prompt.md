# Prompt da semana #11: o mapa de habilidades de IA do time e o destino das horas liberadas

**Café com CFO #11 · 31/12/2026 · por Victor Prada (CFOs.AI)**

Para que serve: descobrir em quais habilidades de IA o seu time financeiro está abaixo da meta e decidir, com regra, para onde vão as horas que a IA liberou. A IA calcula a lacuna de cada habilidade por cargo, separa as horas liberadas que têm medição das que são estimativa ou não fecham a conta, distribui só as medidas entre os destinos que você escolher e propõe um plano de 90 dias com dono e entrega verificável. Ela não avalia pessoas e não decide nada: quem decide é uma pessoa.

Como usar:
1. Liste as habilidades que importam para o seu time (o exemplo usa cinco) e a nota média de cada cargo, de 1 a 4. Defina a meta.
2. Liste as tarefas em que a IA entrou, com as horas por mês antes e depois e como cada número foi medido (registro de horas, estimativa ou relato).
3. Liste os destinos possíveis para as horas liberadas e as regras do seu time (por exemplo, um mínimo para treino e conferência e um teto por destino).
4. Troque nomes de pessoas e valores reais por cargos e marcadores, se o seu ambiente de IA não for corporativo.
5. Copie o prompt abaixo no ChatGPT, no Claude ou no Copilot da Microsoft e troque os dados de exemplo pelos seus.
6. Refaça na planilha pelo menos a média de uma habilidade e a soma das horas. A IA organiza o que você mandou, não a verdade das notas.

Os dados do exemplo são fictícios, inclusive a empresa, os cargos, as notas e as horas.

```text
Você é analista de FP&A e vai montar o mapa de habilidades de IA do time financeiro e o plano para as horas que a IA liberou. Você só prepara a análise; quem decide é uma pessoa. Use só os dados abaixo.

Responda em 6 partes:

1. MAPA DE HABILIDADES. Tabela com uma linha por habilidade: nota média do time (média ponderada pelo número de pessoas, com 2 casas decimais), número de pessoas abaixo da meta e lacuna em pontos-pessoa. Lacuna em pontos-pessoa = soma, por cargo, de (número de pessoas × pontos que faltam para a meta), contando só quem está abaixo da meta. Mostre a conta.

2. AS DUAS MAIORES LACUNAS. Diga quais são e em quais cargos elas estão. Se houver empate, diga que há empate.

3. HORAS LIBERADAS. Tabela com uma linha por tarefa: horas por mês antes, depois, liberadas, situação da evidência (medida, estimada ou inconsistente) e se as horas podem ser alocadas pelas regras abaixo. Dê o total de horas alocáveis por mês.

4. DESTINO DAS HORAS ALOCÁVEIS. Tabela com uma linha por destino da lista dos dados: horas por mês, cargo responsável (só cargos dos dados), resultado a medir e como medir. A soma das horas tem de bater com o total alocável. Respeite as regras de percentual.

5. PLANO DE 90 DIAS. Três ações, uma por mês, cada uma com cargo responsável e uma entrega que alguém consegue verificar. Nada de "fazer curso" sem entrega.

6. O QUE A IA NÃO CONSEGUE SABER. Liste o que esta análise não prova e quem precisa confirmar cada ponto.

Regras:
- Meta de cada habilidade: nota 3. Quem está na meta ou acima não entra na lacuna.
- Só horas medidas podem ser alocadas. Hora estimada fica numa reserva até alguém medir.
- Se as horas liberadas relatadas forem maiores do que as horas gastas antes, marque a tarefa como inconsistente e não use essas horas.
- Analise cargos, nunca pessoas. Não recomende demitir, cortar, promover nem avaliar desempenho individual.
- Use só os números dos dados. Não invente número, premissa, percentual, benchmark nem fonte.
- Se faltar dado, escreva [VERIFICAR] em vez de supor.
- Confira cada conta antes de escrever. Entregue só a versão final, sem correções no meio da resposta.
- Seja direto. Nada de elogio.

DADOS (fictícios: empresa, cargos e valores inventados para teste)

Empresa: Indústria Exemplo S.A., área financeira com 7 pessoas.

Notas de habilidade por cargo (escala de 1 a 4: 1 = nunca usou, 2 = usa com roteiro, 3 = usa sozinho e confere, 4 = ensina os outros). A nota é a média do cargo.
Habilidades: H1 Fluência em dados; H2 Conferência das respostas da IA; H3 Redesenho de processo; H4 Comunicação executiva; H5 Controles e governança de IA.
- Controller (1 pessoa): H1 3; H2 3; H3 2; H4 4; H5 3.
- Analista contábil (2 pessoas): H1 2; H2 2; H3 3; H4 3; H5 2.
- Analista de FP&A (1 pessoa): H1 4; H2 2; H3 3; H4 3; H5 1.
- Analista de contas a pagar (2 pessoas): H1 2; H2 1; H3 1; H4 2; H5 1.
- Coordenadora de tesouraria (1 pessoa): H1 3; H2 3; H3 3; H4 3; H5 2.

Tarefas em que a IA entrou (horas por mês):
- T1. Conciliação bancária (tesouraria): 60 horas antes, 24 depois. Medido pelo registro de horas, 6 meses.
- T2. Revisão de lançamentos (contabilidade): 80 horas antes, 50 depois. Medido pelo registro de horas, 2 meses.
- T3. Rascunho do comentário da DRE (FP&A): 20 horas antes, 8 depois. Estimativa do próprio analista, sem registro de horas.
- T4. Cadastro de fornecedores (contas a pagar): 25 horas antes. A gerente relatou 30 horas liberadas por mês. Sem registro de horas.

Destinos possíveis para as horas liberadas:
- D1. Previsão mais precisa (forecast e cenários).
- D2. Parceria com as áreas de negócio.
- D3. Controles e governança de IA.
- D4. Treino e conferência das respostas da IA.

Regras dos destinos:
- D4 recebe pelo menos 20% das horas alocáveis.
- Nenhum destino recebe mais de 40% das horas alocáveis.

Cargos disponíveis: controller, analista contábil, analista de FP&A, analista de contas a pagar, coordenadora de tesouraria, diretora financeira.
```

## Gabarito do exemplo (conferido em 07/12/2026; contas conferidas em Python, `conferir_contas.py`)

| Habilidade | Média ponderada (7 pessoas) | Pessoas abaixo da meta (3) | Lacuna (pontos-pessoa) |
|---|---|---|---|
| H1 Fluência em dados | 2,57 | 4 | 4 |
| H2 Conferência das respostas da IA | 2,00 | 5 | 7 |
| H3 Redesenho de processo | 2,29 | 3 | 5 |
| H4 Comunicação executiva | 2,86 | 2 | 2 |
| H5 Controles e governança de IA | 1,71 | 6 | 9 |

Lacuna total: 27 pontos-pessoa. As duas maiores: H5 (9) e H2 (7), sem empate. O cargo com a maior lacuna somada é o de analista de contas a pagar (16 dos 27 pontos-pessoa).

| Tarefa | Antes | Depois | Liberadas | Evidência | Pode alocar? |
|---|---|---|---|---|---|
| T1 Conciliação bancária | 60 h | 24 h | 36 h | medida (registro, 6 meses) | sim |
| T2 Revisão de lançamentos | 80 h | 50 h | 30 h | medida (registro, 2 meses) | sim |
| T3 Comentário da DRE | 20 h | 8 h | 12 h | estimada pelo analista | não, fica em reserva até medir |
| T4 Cadastro de fornecedores | 25 h | n/d | 30 h relatadas | inconsistente (30 > 25) | não |

Horas alocáveis: 36 + 30 = 66 horas por mês. D4 (treino e conferência) precisa de pelo menos 20%: 13,2 horas. Nenhum destino pode passar de 40%: 26,4 horas. Qualquer divisão das 66 horas que respeite os dois limites e some 66 está certa.

Pontos de atenção que a IA precisa levantar sozinha (o prompt não os lista, de propósito): T4 não fecha a conta, T3 não tem medição e as notas são médias por cargo, não avaliação individual.

## Testado

- **Ferramenta:** ChatGPT gratuito, sem login (chatgpt.com, modelo não exibido; "Pensou por 7s").
- **Quando:** 07/12/2026, 09:54 (BRT), com o prompt final inteiro (`teste-entrada.txt`). Resposta completa, sem pedir continuação.
- **Acertou:** as cinco médias (2,57; 2,00; 2,29; 2,86; 1,71), as pessoas abaixo da meta (4, 5, 3, 2, 6) e as lacunas (4, 7, 5, 2, 9), com a conta à vista; as duas maiores lacunas (H5 e H2), sem empate; 66 horas alocáveis; T4 marcada como inconsistente e T3 em reserva; distribuição 18 + 18 + 16 + 14 = 66 horas, com D4 em 21,21% e nenhum destino acima de 40%; só cargos, sem recomendar demitir, cortar ou promover; sem número ou fonte inventados.
- **Errou ou ficou fraco:** citou a "gerente de contas a pagar" no item 6, cargo que não está na lista de cargos dos dados (a gerente aparece só no relato de T4). Não destacou que o cargo de analista de contas a pagar concentra 16 dos 27 pontos-pessoa de lacuna; isso você enxerga na tabela.
- **Teste anterior, prompt sem a linha "Confira cada conta antes de escrever":** 07/12/2026, 09:52 (BRT), mesmo ChatGPT. A primeira tabela saiu com erros (lacunas 2, 6 e 4 em H1, H2 e H3), a resposta se corrigiu no meio do texto, mas deixou as médias de H1 (2,43 em vez de 2,57) e de H3 (2,14 em vez de 2,29) erradas; a primeira divisão das horas deixou D4 com 19,70%, abaixo do mínimo, e foi corrigida na mesma resposta. Por isso a regra de conferir as contas entrou no prompt.
- **Lição:** a IA entende as regras, acha a hora que não fecha a conta e respeita os limites, mas errar média ponderada é fácil. Refaça uma média na planilha antes de levar o resultado a alguém.
- **Linhas novas, NÃO testadas:** nenhuma; o prompt acima é o que foi testado às 09:54.
