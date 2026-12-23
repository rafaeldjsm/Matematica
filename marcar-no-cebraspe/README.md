# Marcar ou deixar em branco no Cebraspe?


Desde que comecei minha trajetória em concursos públicos, tanto estudando quanto dando aula, eu sempre falava o quanto era importante saber "chutar".

Já vi muita gente, e até professor, falando: "se tem dúvida, no CESPE, melhor não marcar para não perder pontos". Eu ouvia isso e pensava: cara, como podem ser tão enviesados pelo medo?

A dúvida de todo mundo era a mesma: na prova do Cebraspe, onde uma errada anula uma certa, vale a pena chutar ou deixar em branco? A resposta é que não tem resposta única. Depende da sua esperança matemática.


### 1. Quando você não tem certeza nenhuma, sua esperança é zero

Se você chuta totalmente no escuro, sua chance é 50% de acertar e 50% de errar. Na conta de pontos líquidos:

- Acerto: +1
- Erro: -1
- Branco: 0

Esperança = 0,5 × 1 + 0,5 × (-1) = 0.

Ou seja, o puro chute não ajuda nem prejudica, em média. É zero. Mas atenção: esperança zero não é risco zero. Em 20 itens no escuro, o desvio do saldo é de cerca de 4,5 pontos. A média é zero, o resultado de uma prova específica quase nunca é.

### 2. Quando a certeza passa de 50%, a conta vira positiva

Agora muda tudo quando você não está chutando 100% no escuro. Se consegue eliminar uma leitura, se tem uma intuição forte, ou se lembra de ter visto aquilo, sua chance já não é mais 50%.

Digamos que sua chance de acertar seja 70%:

Esperança = 0,7 × 1 + 0,3 × (-1) = 0,4 ponto por item.

E 0,4 por item, multiplicado por 10 ou 15 itens, vira ponto líquido decisivo em prova de concurso. É isso que muita gente não entende: deixar em branco quando você tem 60% ou 70% de certeza é jogar ponto fora.

A regra geral é simples: esperança por item = 2p - 1, onde p é sua probabilidade de acerto. Acima de 50%, positiva. Abaixo, negativa. Em 50%, zero.

| Probabilidade de acerto | Esperança por item | Esperança em 20 itens | Prob. de saldo positivo em 20 itens |
|---:|---:|---:|---:|
| 50% | 0,00 | 0,0 | 41,2% |
| 55% | +0,10 | +2,0 | 59,1% |
| 60% | +0,20 | +4,0 | 75,5% |
| 65% | +0,30 | +6,0 | 87,8% |
| 70% | +0,40 | +8,0 | 95,2% |
| 80% | +0,60 | +12,0 | 99,7% |

Números da simulação em `simulacao_certo_errado.py`, distribuição binomial exata, sem sorteio.

### 3. Simulando a prova inteira: histograma e distribuição teórica

Uma coisa é a esperança de um item isolado. Outra é a distribuição da nota quando você marca a prova toda. Para enxergar isso, simulei uma prova ilustrativa de 120 itens, todos marcados, com probabilidades de acerto variadas: 60 itens a 90%, 30 a 75%, 20 a 65% e 10 a 55%. Sorteei 100 mil provas por Monte Carlo e montei o histograma das notas líquidas. Por cima, a distribuição teórica exata, que com probabilidades diferentes por item é a de Poisson-binomial, calculada por convolução.

![Histograma de 100 mil provas Cebraspe simuladas com a distribuição teórica exata sobreposta](histograma_simulacao_cebraspe.png)

*Simulação ilustrativa, não resultado de prova real: 100 mil provas sorteadas de 120 itens marcados, com probabilidades de acerto de 55% a 90%. As barras são as frequências simuladas; a linha, a distribuição teórica exata. Código executável em `simulacao_prova_cebraspe.ipynb`, nesta pasta.*

A média teórica é 70 pontos e o desvio-padrão, cerca de 8,5. A simulação reproduz os dois: média de 70,01 e desvio de 8,48. Contra um corte ilustrativo de 60 pontos, a probabilidade teórica de passar é de 90,0%, e a simulada, 90,2%. A diferença é ruído de amostragem.

O ponto que interessa: mesmo marcando tudo acima de 50%, a nota oscila bastante em torno da média. É essa oscilação que faz a distância até o corte importar tanto quanto a esperança. A esperança diz para onde a nota tende; o desvio diz o quanto ela pode fugir disso numa prova só.

### 4. O corte muda a utilidade: variância também decide

Esperança não é tudo, porque aprovação não é linear na nota. É uma função degrau: abaixo do corte, zero; acima, dentro. Isso muda a leitura da variância.

- Quem está **abaixo do corte** deve arriscar mais. Variância é aliada: mesmo o chute puro, esperança zero, cria chance de atravessar o corte que o branco não cria.
- Quem está **acima do corte com folga** deve proteger. Variância é inimiga: marcar item de 55% pode derrubar uma nota que já passava.
- Perto do corte, a pergunta certa não é "qual é a esperança?", e sim "marcar aumenta minha probabilidade de passar?".

Há ainda mínimos por bloco em muitos editais. Item em bloco onde você já bateu o mínimo com folga e item em bloco apertado não valem a mesma coisa, mesmo com a mesma probabilidade.

### 5. Calibre a sua confiança, com registro

Tudo isso depende de um número que ninguém conhece de cabeça: a sua probabilidade real quando você diz "tenho 70% de certeza". A maioria das pessoas é mal calibrada, confiante demais.

O antídoto é registro. Em simulados e questões de treino, anote a confiança antes de ver o gabarito: 50, 60, 70, 80, 90%. Depois de algumas centenas de itens, compare: dos itens em que você disse 70%, acertou quantos? Se acertou 55%, sua régua está torta e a decisão de marcar muda. Confiança calibrada é o que transforma a fórmula em estratégia.

### 6. Meu bizu na hora da prova

Quando tenho um bom nível de certeza, marco logo o item que acho correto e sigo em frente, sem gastar tempo com o que já está resolvido.

Quando bate a dúvida, eu não deixo aquilo solto na cabeça. Escrevo um **C**e, um C grande com um e pequeno ao lado, quando estou pendendo para certo. E escrevo um **E**c, um E grande com um c pequeno, quando estou pendendo para errado.

A letra grande é para onde a balança está pesando. A pequena é a dúvida que continua ali. Assim, quando volto no item, não começo do zero: já sei para que lado eu estava inclinado e consigo decidir com mais calma, lembrando da esperança matemática. Se a inclinação passa de 50%, deixar em branco é jogar ponto fora.

### Conclusão

Não marque por medo nem deixe em branco por medo. Marque quando sua probabilidade calibrada de acerto passa de 50%, ajuste o apetite a risco pela sua distância do corte e dos mínimos por bloco, e trate o chute puro como o que ele é: esperança zero com variância alta, útil para quem precisa atravessar o corte, inútil para quem já está do outro lado.

Este texto é método, não recomendação pessoal de prova. Cada edital tem pesos, mínimos e cortes próprios; confira o seu antes de decidir.
