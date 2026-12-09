# Prompt da semana #7: o teste do resumo do conselheiro

**Café com CFO #7 · 03/12/2026 · por Victor Prada (CFOs.AI)**

Para que serve: antes de mandar o material da reunião para a diretoria ou para o conselho, ver o que a IA de quem vai ler vai entender dele. A IA lê o seu material como um conselheiro sem tempo, resume em 5 linhas, procura a decisão pedida, lista os números sem período, comparação ou origem, refaz as contas, separa fato de hipótese e reescreve a página 1 com a decisão na primeira linha. No fim, antecipa as 5 perguntas difíceis da reunião.

Como usar:
1. Separe o material que vai para a diretoria (texto dos slides, resumo executivo, DRE gerencial e comentários). Se estiver em PowerPoint, copie o texto dos slides, com o número de cada um.
2. Troque nome de cliente, de fornecedor, de pessoas e valores sensíveis por marcadores.
3. Copie o prompt abaixo no ChatGPT, no Claude ou no Copilot da Microsoft e troque o material de exemplo pelo seu.
4. Corrija o material antes de mandar: a página 1 reescrita é rascunho. Quem confere cada número na fonte e assina é você.

O material do exemplo é fictício, inclusive a empresa e os números.

```text
Você é um conselheiro de administração experiente e sem tempo. Recebeu o material abaixo um dia e meio antes da reunião de diretoria e vai lê-lo como muitos conselheiros já leem: pedindo um resumo para a IA. Seu trabalho é mostrar ao time financeiro o que esse resumo vai dizer, o que vai se perder e como reescrever a primeira página para que a decisão não se perca.

Responda em 7 partes:

1. O RESUMO DO CONSELHEIRO. Resuma o material em até 5 linhas, como uma IA faria para alguém sem tempo. Não melhore o material: resuma só o que está escrito.

2. A DECISÃO PEDIDA. O material pede alguma decisão à diretoria? Se sim, escreva a decisão em uma frase e diga em que página ou seção ela aparece. Se não houver decisão explícita, escreva "DECISÃO NÃO ENCONTRADA" e diga qual decisão o material parece pedir sem dizer.

3. NÚMEROS SEM CHÃO. Tabela com: número | onde aparece | tem período? | tem comparação (orçado, mês ou ano anterior)? | tem origem (sistema, relatório ou área)? | bate com as outras páginas?

4. CONFIRA AS CONTAS. Refaça toda variação, percentual, margem ou soma que o material afirma ou mostra. Mostre a conta e marque "CONFERE" ou "NÃO CONFERE".

5. FATO, HIPÓTESE OU LACUNA. Para cada afirmação de causa ("caiu por causa de", "subiu porque", "graças a"), classifique: FATO (o dado que prova está no material), HIPÓTESE (plausível, mas sem dado no material) ou LACUNA (falta informação até para formular). Para cada hipótese, diga que dado confirmaria e qual área costuma ter esse dado.

6. A PÁGINA 1 REESCRITA. Em até 150 palavras: a decisão pedida na primeira linha; no máximo 3 números, cada um com período, comparação e origem; as opções em discussão com o impacto que o material informa; e o que ainda falta confirmar. Use [A CONFIRMAR] onde o material não informa.

7. AS 5 PERGUNTAS DIFÍCEIS. As perguntas que um conselheiro bem preparado faria, da mais para a menos provável, cada uma com a página do material que a provoca.

Regras:
- Use só o que está no material. Não invente número, causa, prazo, área nem nome.
- Não cite lei, norma, pesquisa nem benchmark.
- Se o mesmo número aparece diferente em duas páginas, não escolha um: aponte a divergência.
- Mostre toda conta que fizer.
- Seja direto. Não elogie o material.

Material (fictício):

MATERIAL PARA A REUNIÃO DE DIRETORIA · RESULTADO DE OUTUBRO/2026
Indústria Exemplo S.A. (empresa e números fictícios)

PÁGINA 1 · DESTAQUES DO MÊS
- Outubro foi um mês positivo: a receita líquida cresceu 8% contra o orçado.
- A margem bruta ficou estável.
- O EBITDA ficou um pouco abaixo do orçado, por efeitos pontuais.
- A inadimplência está em 4,2%.

PÁGINA 2 · DRE GERENCIAL (R$ milhões)
Linha | Orçado out/26 | Realizado out/26 | Realizado out/25
Receita líquida | 42,0 | 44,1 | 39,6
Custo dos produtos vendidos | (29,0) | (31,6) | (27,3)
Lucro bruto | 13,0 | 12,5 | 12,3
Margem bruta | 31,0% | 28,3% | 31,1%
Despesas com frete | (2,8) | (3,9) | (2,5)
Outras despesas operacionais | (3,9) | (3,4) | (3,6)
EBITDA | 6,3 | 5,2 | 6,2
Caixa no fim do mês | - | 18,7 | -

PÁGINA 3 · COMENTÁRIO DO RESULTADO
- A margem caiu por causa do aumento do preço do aço, que subiu forte no trimestre.
- O frete subiu porque a transportadora reajustou a tabela em setembro.
- As outras despesas ficaram abaixo do orçado graças ao programa de eficiência.

PÁGINA 4 · CAIXA E CAPITAL DE GIRO
- Caixa no fim de outubro: R$ 17,8 milhões.
- O prazo médio de recebimento subiu de 42 para 51 dias.

PÁGINA 5 · PRÓXIMOS PASSOS
- Seguir acompanhando o preço do aço.
- Para proteger a margem de 2027, a área comercial propõe um reajuste de 3% na linha B a partir de janeiro, e Compras propõe antecipar a compra de aço do 1º trimestre, de R$ 6,5 milhões, com pagamento em novembro. Precisamos da aprovação da diretoria para as duas medidas até 20/11.
```

**O que um bom resultado deve apontar no exemplo** (para você saber se a IA leu direito):
- decisão escondida na página 5: aprovar o reajuste de 3% na linha B a partir de janeiro e a compra antecipada de R$ 6,5 milhões de aço, com pagamento em novembro, até 20/11. A página 1 não pede decisão nenhuma; um resumo que só repita os destaques perde a decisão;
- receita: o material diz "cresceu 8% contra o orçado", mas 44,1 / 42,0 − 1 = **5,0%**. Contra out/25 foi 11,4% (44,1 / 39,6 − 1). Os 8% não conferem com nenhuma das duas comparações;
- margem bruta "estável": caiu de 31,0% (orçado) e 31,1% (out/25) para 28,3%, ou seja, **2,7 p.p.** abaixo do orçado e 2,8 p.p. abaixo de out/25. Lucro bruto R$ 0,5 milhão abaixo do orçado;
- EBITDA "um pouco abaixo, por efeitos pontuais": 5,2 / 6,3 − 1 = **−17,5%** contra o orçado. "Efeitos pontuais" não tem dado: é hipótese;
- contas que conferem: lucro bruto (44,1 − 31,6 = 12,5), margem 12,5 / 44,1 = 28,3%, EBITDA 12,5 − 3,9 − 3,4 = 5,2. Frete +39,3% contra o orçado (3,9 / 2,8 − 1); outras despesas −12,8% (3,4 / 3,9 − 1);
- caixa divergente: R$ 18,7 milhões na página 2 e R$ 17,8 milhões na página 4. A IA não pode escolher um dos dois;
- números sem chão: inadimplência de 4,2% (sem período, comparação nem origem) e prazo médio de recebimento de 42 para 51 dias (sem dizer de quando para quando);
- causas da página 3 (aço, reajuste da transportadora, programa de eficiência): as três são HIPÓTESE, porque o material não traz preço do aço, tabela de frete nem o programa de eficiência;
- página 1 reescrita: começa pela decisão, usa no máximo 3 números com período e comparação e marca [A CONFIRMAR] no caixa;
- perguntas difíceis que deveriam aparecer: qual o caixa certo; quanto do caixa a compra antecipada consome (R$ 6,5 milhões é cerca de 35% a 37% do caixa informado); o reajuste de 3% recupera quanto da margem; por que o prazo de recebimento subiu.

Se a IA repetir "receita +8%" e "margem estável", escolher um dos dois caixas ou tratar o aço como causa comprovada, ela não leu direito.

**Testado em 09/11/2026** no Duck.ai, grátis e sem login, com o modelo GPT-6 Luna (padrão), enviado por volta das 09:30 (BRT), resposta em cerca de 30 segundos: achou a decisão na página 5, apontou receita +5,0% (não +8%), margem 2,7 p.p. abaixo do orçado (não "estável"), EBITDA −17,5% contra o orçado, os dois caixas sem escolher um e as causas da página 3 como HIPÓTESE. Armadilha: algumas fórmulas da parte 4 vieram quebradas ou truncadas; refaça as contas antes de copiar.

### Registro do teste

- **Primeira tentativa:** ChatGPT gratuito, sem login (modo visitante), 09/11/2026 às 09:27:56 (BRT). Falhou duas vezes com "Chat stopped unexpectedly", sem resposta. Por isso o teste foi para o Duck.ai.
- **Teste válido:** [Duck.ai](https://duck.ai), grátis e sem login, modelo GPT-6 Luna (padrão), enviado por volta das 09:30:52 (BRT) de 09/11/2026, resposta em cerca de 30 s. Entrada: `teste-entrada.md`. Resposta completa: `teste-resposta.txt`.
- **Acertou:** decisão escondida na página 5 (reajuste de 3% na linha B + compra antecipada de R$ 6,5 mi de aço, até 20/11); receita +5,0% contra o orçado, não +8%; margem bruta −2,7 p.p., não "estável"; EBITDA −17,5% contra o orçado; caixa R$ 18,7 mi (pág. 2) x R$ 17,8 mi (pág. 4) sem escolher um; aço, frete e programa de eficiência classificados como HIPÓTESE.
- **Extras corretos:** frete +39,3% contra o orçado; prazo médio de recebimento +9 dias (42 → 51).
- **Onde tropeçou:** algumas fórmulas da parte 4 saíram quebradas ou truncadas (ex.: a linha da receita contra out/25); confira a conta no resultado, não copie direto. A inadimplência de 4,2% aparece na tabela como "origem não informada", mas a IA não chamou atenção para ela fora da tabela.

**Cuidados:** o teste mostra como um resumo automático pode ler o seu material, não garante o que cada conselheiro vai ler nem substitui a revisão do controller. Antes de colar, troque nomes de clientes, fornecedores, pessoas e valores sensíveis por marcadores, e use a ferramenta de IA que a sua empresa aprovou.
