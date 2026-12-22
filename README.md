# README proposto — repositório Matematica (não publicado)

Proposta preparada localmente em 22/12/2026, a partir do inventário de
22/12/2026 (26 notebooks). **Não substitui o README atual**; é só o texto
candidato para quando Rafael aprovar publicar. O README atual indexa só
3 notebooks (beecrowd 1435 e os dois do rato no labirinto); esta proposta
lista os 26 com links relativos e cria a seção de versões melhoradas.

Antes de publicar, conferir:

1. Os nomes `Digit_canceling_fractions_sol2.ipynb` e
   `Digit_canceling_fractions_sol3.ipynb`, expandidos da abreviação do
   inventário.
2. Os nomes dos arquivos da pasta `melhorados/` abaixo são **propostos**;
   ajustar aos nomes reais das versões melhoradas quando elas entrarem
   no repositório.
3. Se algum notebook entrou ou saiu do repositório depois de 22/12/2026.

Tudo abaixo da linha é o conteúdo proposto do README.

---

# Matematica

Questões de matemática com soluções analíticas e numéricas em notebooks:
fractais, probabilidade geométrica, Project Euler, estatística e
exercícios resolvidos.

## Versões melhoradas

Cinco notebooks ganharam versão reescrita e documentada, com texto
explicativo, figuras refeitas e conclusão. Os originais continuam no
repositório, nos links do índice abaixo; as versões melhoradas ficam na
pasta `melhorados/`.

| Tema | Versão melhorada | Original |
|---|---|---|
| Conjuntos de Julia e Mandelbrot | [fract_julia_melhorado.ipynb](melhorados/fract_julia_melhorado.ipynb) | [fract_julia.ipynb](fract_julia.ipynb) |
| Segmento aleatório no quadrado (constante de Robbins) | [Seg_lin_proba_melhorado.ipynb](melhorados/Seg_lin_proba_melhorado.ipynb) | [Seg_lin_proba.ipynb](Seg_lin_proba.ipynb) |
| Primos como soma de dois quadrados | [gaussian_ring_melhorado.ipynb](melhorados/gaussian_ring_melhorado.ipynb) | [gaussian_ring.ipynb](gaussian_ring.ipynb) |
| Visualizações de `x & y` (AND bit a bit) | [graph_bitwise_and_melhorado.ipynb](melhorados/graph_bitwise_and_melhorado.ipynb) | [graph_bitwise_and.ipynb](graph_bitwise_and.ipynb) |
| Binomial, aproximação normal e modelo CESPE/CEBRASPE | [bin_aprox_gauss_melhorado.ipynb](melhorados/bin_aprox_gauss_melhorado.ipynb) | [bin_aprox_gauss.ipynb](bin_aprox_gauss.ipynb) |

## Índice completo

### Curiosidades e problemas

- [fract_julia.ipynb](fract_julia.ipynb) — conjuntos de Julia (6 valores
  de c) e Mandelbrot (z² + c e z³ + c), 8 figuras
- [Seg_lin_proba.ipynb](Seg_lin_proba.ipynb) — comprimento médio do
  segmento entre dois pontos aleatórios no quadrado unitário (constante
  de Robbins): Monte Carlo, integral e o truque da diferença de
  uniformes
- [gaussian_ring.ipynb](gaussian_ring.ipynb) — primos p = x² + y²
  (p = 2 ou p ≡ 1 mod 4), pares até 1000
- [graph_bitwise_and.ipynb](graph_bitwise_and.ipynb) — visualizações de
  `x & y`: superfície, heatmap, contornos e filtro por potência de 2
- [Digit_canceling_fractions.ipynb](Digit_canceling_fractions.ipynb) —
  frações curiosas com cancelamento de dígitos, por força bruta
  (versões alternativas:
  [sol2](Digit_canceling_fractions_sol2.ipynb),
  [sol3](Digit_canceling_fractions_sol3.ipynb))
- [Truncatable primes.ipynb](Truncatable%20primes.ipynb) — Project Euler
  37: primos truncáveis, com crivo de Eratóstenes
- [ProjectEuler_64__square_roots.ipynb](ProjectEuler_64__square_roots.ipynb)
  — Project Euler 64: período ímpar das frações contínuas de √n
- [Math_problems.ipynb](Math_problems.ipynb) — BER × SNR e probabilidade
  de sorteio
- [beecrowd_1435.ipynb](beecrowd_1435.ipynb) — matriz quadrada I
  (beecrowd 1435), 3 soluções
- [caminhoab_90g.ipynb](caminhoab_90g.ipynb) — rato no labirinto:
  caminho mais curto com 4 vizinhos
- [caminhoab_diag.ipynb](caminhoab_diag.ipynb) — idem, com 8 vizinhos
  (diagonais)
- [Matriz_vandermonde/Vandermonde.ipynb](Matriz_vandermonde/Vandermonde.ipynb)
  — determinante de Vandermonde com raízes da unidade: recorrência ×
  numpy (versão alternativa:
  [Vandermonde_abr22.ipynb](Matriz_vandermonde/Vandermonde_abr22.ipynb))
- [logica_proposicional.ipynb](logica_proposicional.ipynb) —
  tabelas-verdade e tautologia de De Morgan
- [newton_raph.ipynb](newton_raph.ipynb) — Newton-Raphson e série de
  Taylor de eˣ, com erro de truncamento

### Estatística e probabilidade

- [bin_aprox_gauss.ipynb](bin_aprox_gauss.ipynb) — binomial e
  aproximação normal; chute em prova de 5 alternativas e modelo
  CESPE/CEBRASPE (marcar tudo × só certeza)
- [fgv2019_stat_df.ipynb](fgv2019_stat_df.ipynb) — estatísticas de
  ordem: simulação de 150 mil amostras de 5 uniformes × densidades
  analíticas (versão enxuta: [fgv2019_stat.ipynb](fgv2019_stat.ipynb))
- [tlc_exemplo.ipynb](tlc_exemplo.ipynb) — Teorema Central do Limite:
  médias e percentis amostrais
- [simulacao_amostragem.ipynb](simulacao_amostragem.ipynb) — população
  normal e distribuição da média de amostras de 25
- [best_fit_distribution_cnb.ipynb](best_fit_distribution_cnb.ipynb) —
  ajuste da melhor distribuição (scipy) a dados
- [vies_linear_reg_exponencial/best_adjust.ipynb](vies_linear_reg_exponencial/best_adjust.ipynb)
  — viés de linearizar ln(y) = a + bx × ajuste exponencial direto
- [lista_cal2.ipynb](lista_cal2.ipynb) — Cálculo 2: pontos críticos com
  restrição e derivadas parciais, com gráficos de contorno e superfície
- [matplotlib-linear-regression-animation.ipynb](matplotlib-linear-regression-animation.ipynb)
  — animação de regressão linear; material de terceiro (Bindi Chen,
  artigo no Medium, licença BSD declarada no notebook), mantido como
  referência de estudo

## Como rodar

Abra os notebooks no Jupyter ou no Colab e execute as células em ordem.
Alguns notebooks antigos são registros de estudo: podem ter pouco texto
explicativo, não ter saída salva ou pedir um valor com `input()`. As
versões da pasta `melhorados/` são as documentadas e reproduzíveis de
ponta a ponta.
