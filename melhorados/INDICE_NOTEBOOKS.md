# Índice documentado — demais notebooks do repositório Matematica

Preparação local de 22/12/2026. Nada foi publicado, apagado ou alterado
no repositório; este índice é só o registro de decisão para uma eventual
organização futura.

**Base:** `inventario_2026-12-22.md` (levantamento somente leitura de
22/12/2026, leitura célula a célula dos 26 notebooks do repo
`rafaeldjsm/Matematica`: 23 na raiz, 2 em `Matriz_vandermonde/` e 1 em
`vies_linear_reg_exponencial/`). Este índice não reabriu os notebooks;
tema, estado e bugs vêm do inventário.

## Escopo e critério

Dos 26 notebooks, 5 de destaque ganham versão melhorada separada e ficam
**fora** deste índice:

| Destaque (versão melhorada separada) | Tema |
|---|---|
| `fract_julia.ipynb` | Conjuntos de Julia e Mandelbrot |
| `Seg_lin_proba.ipynb` | Segmento aleatório no quadrado unitário (constante de Robbins) |
| `gaussian_ring.ipynb` | Primos como soma de dois quadrados |
| `graph_bitwise_and.ipynb` | Visualizações de `x & y` |
| `bin_aprox_gauss.ipynb` | Binomial, aproximação normal e modelo CESPE/CEBRASPE |

Os outros **21 notebooks** entram neste índice.

**Critério declarado:** exercício menor, duplicado, rascunho ou material
de terceiro não é reescrito agora. Para esses, o índice apenas registra
tema, estado e uma recomendação por notebook, para a decisão ficar
documentada sem gastar reescrita onde o retorno é baixo. Reescrever fica
reservado aos 5 de destaque; os demais só voltam à fila se Rafael
decidir, um a um.

### Significado das recomendações

- **Manter** — fica como está no repositório, como registro de estudo ou
  exercício resolvido; sem destaque e sem reescrita.
- **Arquivar** — sair da vitrine (pasta de arquivo ou fora do índice do
  README), sem apagar o arquivo; o registro continua existindo.
- **Fundir versões** — há duplicação ou sobreposição temática; consolidar
  numa versão canônica e tirar as demais da vitrine, depois de conferir
  se alguma guarda algo único.
- **Melhorar depois** — tem valor para virar material apresentável, mas
  não nesta rodada; fica na fila com o que falta anotado.

### Resumo das recomendações (21 notebooks)

| Recomendação | Quantidade | Notebooks |
|---|---|---|
| Manter | 7 | `beecrowd_1435`, `caminhoab_90g`, `caminhoab_diag`, `newton_raph`, `tlc_exemplo`, `best_adjust`, `lista_cal2` |
| Melhorar depois | 5 | `Truncatable primes`, `ProjectEuler_64__square_roots`, `Math_problems`, `logica_proposicional`, `fgv2019_stat_df` |
| Fundir versões | 7 | `Digit_canceling_fractions` ×3, `Vandermonde` ×2, `fgv2019_stat`, `simulacao_amostragem` |
| Arquivar | 2 | `best_fit_distribution_cnb`, `matplotlib-linear-regression-animation` |
| **Total** | **21** | 5 de destaque + 21 deste índice = 26 do inventário |

## Duplicações conhecidas

| Grupo | Versões | Leitura |
|---|---|---|
| Frações com cancelamento de dígitos | `Digit_canceling_fractions.ipynb`, `Digit_canceling_fractions_sol2.ipynb`, `Digit_canceling_fractions_sol3.ipynb` | Três versões da mesma solução (enunciado em inglês, força bruta, 2 células markdown + 1 de código cada, sem saídas salvas). Fundir numa canônica; as outras duas saem da vitrine. |
| Determinante de Vandermonde | `Matriz_vandermonde/Vandermonde.ipynb`, `Matriz_vandermonde/Vandermonde_abr22.ipynb` | Duas versões quase idênticas (4 markdown + 2 código cada, LaTeX bom, código com `input()`). Fundir; escolher a canônica comparando as diferenças, não pelo nome. |
| Estatísticas de ordem (FGV 2019) | `fgv2019_stat_df.ipynb` (completa, 3/7, 3 PNG) e `fgv2019_stat.ipynb` (enxuta, 0/2, sem PNG) | A `_df` é a versão completa e fica como candidata a melhorar depois; a enxuta é absorvida nela e sai da vitrine. |
| Sobreposição temática (não é duplicação de arquivo) | `simulacao_amostragem.ipynb` e `tlc_exemplo.ipynb` | Ambos tratam da distribuição da média amostral. O `tlc_exemplo` é o didático (3 markdown, 3 PNG) e fica; o `simulacao_amostragem` é rascunho curto sem texto (1/4, 1 PNG) e pode ser absorvido nele. O tema também já aparece, narrado, no destaque `bin_aprox_gauss`. |

Par que **não** é duplicação: `caminhoab_90g.ipynb` e
`caminhoab_diag.ipynb` são o mesmo problema (rato no labirinto) com 4 e
8 vizinhos — variantes complementares, ambas já indexadas no README
atual. Recomendação é manter o par.

## Bugs latentes e limitações de reprodução conhecidos

- **`logica_proposicional.ipynb` — bug latente:** as funções `se_entao` e
  `se_esomente` usam a variável global `b` em vez do parâmetro recebido.
  O resultado pode estar certo por acidente (se a global coincidir com o
  argumento) e errado em qualquer outro uso. Corrigir é pré-requisito
  antes de qualquer vitrine; é correção pontual, não reescrita.
- **`input()` interativo** em `Truncatable primes.ipynb`,
  `ProjectEuler_64__square_roots.ipynb` e nas duas versões de
  Vandermonde: não rodam de ponta a ponta sem digitação e estão sem
  saída salva. Ao melhorar/fundir, trocar por parâmetro fixo no topo.
- **`best_fit_distribution_cnb.ipynb`:** origem dos dados não documentada
  no notebook (0 markdown, 2 código, 2 PNG); como está, não é
  reproduzível nem auditável.
- **`matplotlib-linear-regression-animation.ipynb`:** caminho de ffmpeg
  da máquina do autor original; a animação não reproduz em outra máquina
  sem ajuste.
- Fora deste índice, registrado só para não se perder: no destaque
  `gaussian_ring.ipynb`, a função `ehprimo` é frágil para `n` pequeno
  (testa divisores a partir de 2 inclusive) — tratar na versão melhorada.

## Autoria de terceiro

- **`matplotlib-linear-regression-animation.ipynb`** é de terceiro:
  artigo do Medium de Bindi Chen, com licença BSD declarada no próprio
  notebook (dados "cars", 5 markdown + 12 código, sem PNG salvo). Não
  publicar como próprio. Se ficar no repositório, manter a atribuição e
  a licença visíveis; a recomendação aqui é arquivar (fora da vitrine).
- Os demais 20 notebooks deste índice são autorais, ainda que vários
  tragam enunciado copiado da fonte do problema (Project Euler,
  beecrowd, FGV), o que é normal para exercício e não muda a autoria da
  solução.

## Índice detalhado

Células no formato markdown/código, conforme o inventário. "PNG" é o
número de figuras salvas nas saídas do notebook.

### Curiosidades e problemas (13)

| Notebook | Tema | Estado | Recomendação |
|---|---|---|---|
| `Digit_canceling_fractions.ipynb` | Frações curiosas com cancelamento de dígitos, força bruta com combinações | 2/1, 0 PNG; enunciado em inglês, sem saída salva; 1 de 3 versões | **Fundir versões** — virar a canônica do grupo, se for a mais completa |
| `Digit_canceling_fractions_sol2.ipynb` | Idem, segunda versão | 2/1, 0 PNG; sem saída salva | **Fundir versões** — conferir se guarda algo único e sair da vitrine |
| `Digit_canceling_fractions_sol3.ipynb` | Idem, terceira versão | 2/1, 0 PNG; sem saída salva | **Fundir versões** — idem |
| `Truncatable primes.ipynb` | Project Euler 37: primos truncáveis, crivo de Eratóstenes comentado em português | 1/1, 0 PNG; código com `input()`, sem saída salva | **Melhorar depois** — tirar o `input()`, salvar a saída e fechar com o resultado; exercício menor, baixa prioridade |
| `ProjectEuler_64__square_roots.ipynb` | Project Euler 64: período ímpar das frações contínuas de √n, derivação em LaTeX | 2/1, 0 PNG; boa parte matemática em markdown, código com `input()` | **Melhorar depois** — a matemática já está escrita; falta parâmetro fixo, saída salva e conclusão |
| `Math_problems.ipynb` | Dois problemas sem relação: BER × SNR (gráfico seaborn + derivada no sympy) e probabilidade de sorteio (140 números, 5 dele, 2 por sorteio) | 3/11, 2 PNG; rascunho de conversa, não artigo | **Melhorar depois** — só faz sentido dividido em dois notebooks; como está, não destacar |
| `beecrowd_1435.ipynb` | Matriz quadrada I (beecrowd 1435), 3 soluções | 1/6, 0 PNG; exercício de juiz online, já indexado no README | **Manter** — as 3 soluções são o valor do registro |
| `caminhoab_90g.ipynb` | Rato no labirinto: caminho mais curto em matriz 6×11, 4 vizinhos | 2/5, 0 PNG; enunciado com imagem do labirinto, já indexado no README; busca caseira, sem gráfico do caminho | **Manter** — par complementar do `caminhoab_diag`; gráfico do caminho seria melhoria opcional |
| `caminhoab_diag.ipynb` | Idem, com 8 vizinhos (diagonais) | 2/5, 0 PNG; já indexado no README | **Manter** — idem |
| `Matriz_vandermonde/Vandermonde.ipynb` | Determinante de Vandermonde com raízes da unidade: recorrência × numpy | 4/2, 0 PNG; LaTeX bom, código com `input()` | **Fundir versões** — uma das duas vira a canônica, já sem `input()` |
| `Matriz_vandermonde/Vandermonde_abr22.ipynb` | Idem, versão de abril/2022 | 4/2, 0 PNG; quase idêntica à outra | **Fundir versões** — comparar diferenças antes de decidir qual fica |
| `logica_proposicional.ipynb` | Tabelas-verdade, tautologia de De Morgan | 0/8, 0 PNG; rascunho sem markdown; **bug latente**: `se_entao`/`se_esomente` usam a global `b` em vez do parâmetro | **Melhorar depois** — corrigir o bug primeiro (pontual); texto explicativo só se um dia for para a vitrine |
| `newton_raph.ipynb` | Newton-Raphson + série de Taylor de eˣ e erro de truncamento | 1/11, 0 PNG; código de estudo, sem gráfico nem conclusão | **Manter** — registro de estudo; gráfico de convergência + conclusão o tornariam apresentável, sem urgência |

### Estatística e probabilidade (8)

| Notebook | Tema | Estado | Recomendação |
|---|---|---|---|
| `fgv2019_stat_df.ipynb` | Estatísticas de ordem: simulação de 150 mil amostras de 5 uniformes × densidades analíticas f₁..f₅ | 3/7, 3 PNG; simulação + teoria em LaTeX; é a versão completa do par | **Melhorar depois** — candidato secundário a destaque (gráfico pronto, teoria escrita); revisar texto e fechar com conclusão |
| `fgv2019_stat.ipynb` | Idem, versão enxuta | 0/2, 0 PNG; sem texto nem figura | **Fundir versões** — absorver na `_df` e sair da vitrine |
| `tlc_exemplo.ipynb` | Teorema Central do Limite: médias e percentis amostrais de uma distribuição sorteada da lista do scipy | 3/5, 3 PNG; exemplo didático curto | **Manter** — cumpre o papel didático; pode absorver o `simulacao_amostragem` |
| `simulacao_amostragem.ipynb` | População normal e distribuição da média de amostras de 25 | 1/4, 1 PNG; rascunho curto, sem texto | **Fundir versões** — tema coberto pelo `tlc_exemplo` (e pelo destaque `bin_aprox_gauss`); absorver e sair da vitrine |
| `best_fit_distribution_cnb.ipynb` | Ajuste da melhor distribuição (scipy) a dados, figura 16×12 estilo ggplot | 0/2, 2 PNG; só código, origem dos dados não documentada | **Arquivar** — sem documentar a origem dos dados, não é reproduzível; volta se a fonte for registrada |
| `vies_linear_reg_exponencial/best_adjust.ipynb` | Viés de linearizar ln(y) = a + bx × ajuste exponencial direto (scipy.optimize), com referência ao Stack Overflow | 2/1, 1 PNG; curto e referenciado; conversa com a frente de regressão/avaliação | **Manter** — pequeno, correto no escopo e com referência; melhoria futura opcional |
| `lista_cal2.ipynb` | Cálculo 2: pontos críticos com restrição, derivadas parciais, contourf + superfície 3D de cada função | 4/3, 6 PNG; resolução de lista com gráficos bonitos; texto de resolução, não de divulgação | **Manter** — registro de estudo bem-feito; não é material de vitrine sem reescrever o texto |
| `matplotlib-linear-regression-animation.ipynb` | Animação de regressão linear (dados "cars") | 5/12, 0 PNG; **de terceiro** (Bindi Chen, Medium, licença BSD no notebook; caminho de ffmpeg da máquina do autor) | **Arquivar** — não publicar como próprio; se permanecer no repo, com atribuição e licença visíveis |

## Ordem sugerida, se Rafael aprovar mexer nisso um dia

1. Corrigir o bug do `logica_proposicional` (pontual, sem reescrita).
2. Fundir os três grupos duplicados (Digit_canceling ×3, Vandermonde ×2,
   fgv2019 ×2) e absorver `simulacao_amostragem` no `tlc_exemplo`:
   21 notebooks viram 16 na vitrine, sem perder conteúdo.
3. Arquivar `best_fit_distribution_cnb` e
   `matplotlib-linear-regression-animation` (ou manter este último só
   com atribuição visível).
4. Fila de "melhorar depois", nesta ordem de retorno: `fgv2019_stat_df`,
   `ProjectEuler_64__square_roots`, `Truncatable primes`,
   `Math_problems` (dividido) e `logica_proposicional` (texto).

Nada disso foi executado; é só a fila registrada.

## Ressalvas

- Base única: o inventário de 22/12/2026. Se algum notebook entrou,
  saiu ou mudou no repositório depois disso, este índice precisa de
  conferência antes de virar ação.
- Os nomes `Digit_canceling_fractions_sol2.ipynb` e
  `Digit_canceling_fractions_sol3.ipynb` foram expandidos da abreviação
  do inventário (`..._sol2.ipynb`, `..._sol3.ipynb`); conferir a grafia
  exata no repositório antes de publicar qualquer link.
- "Arquivar" e "fundir" aqui nunca significam apagar: significam sair da
  vitrine mantendo o arquivo acessível, decisão reversível.
