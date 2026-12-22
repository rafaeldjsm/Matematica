#!/usr/bin/env python3
"""Vale marcar item incerto no padrão Cebraspe (+1 acerto, -1 erro, 0 branco)?

Resposta curta: em valor esperado, marque se P(acertar) > 0,5.
Mas aprovação é função degrau da nota (corte), então variância também importa:
abaixo do corte, variância ajuda; acima com folga, variância atrapalha.
"""
import numpy as np
from scipy.stats import binom

def resumo(p: float, n: int = 20) -> dict:
    """n itens incertos, cada um com probabilidade p de acerto ao marcar."""
    acertos = np.arange(n + 1)
    probs = binom.pmf(acertos, n, p)
    liquido = 2 * acertos - n          # +1 por acerto, -1 por erro
    return {
        "p": p, "n": n,
        "ev_por_item": 2 * p - 1,
        "ev_total": n * (2 * p - 1),
        "desvio_total": 2 * np.sqrt(n * p * (1 - p)),
        "prob_liquido_positivo": probs[liquido > 0].sum(),
        "prob_liquido_negativo": probs[liquido < 0].sum(),
        "prob_liquido_zero": probs[liquido == 0].sum(),
    }

if __name__ == "__main__":
    print(f"{'p':>5} {'EV/item':>8} {'EV 20 itens':>12} {'desvio':>7} "
          f"{'P(>0)':>7} {'P(<0)':>7} {'P(=0)':>7}")
    for p in (0.50, 0.55, 0.60, 0.65, 0.70, 0.80):
        r = resumo(p)
        print(f"{p:5.2f} {r['ev_por_item']:+8.2f} {r['ev_total']:+12.1f} "
              f"{r['desvio_total']:7.2f} {r['prob_liquido_positivo']:7.1%} "
              f"{r['prob_liquido_negativo']:7.1%} {r['prob_liquido_zero']:7.1%}")
    print("\nEfeito do número de itens incertos com p=0,60:")
    for n in (5, 10, 20, 40):
        r = resumo(0.60, n)
        print(f"n={n:2d}: EV {r['ev_total']:+.1f}, desvio {r['desvio_total']:.2f}, "
              f"P(liquido>0) {r['prob_liquido_positivo']:.1%}, "
              f"P(liquido<0) {r['prob_liquido_negativo']:.1%}")

# --- Edital CGU 2026 (AFFC), item 7.1 e 8.11.2/8.11.4 ---
# P1 básicos: 40 itens x 1 ponto (máx 40), mínimo 8
# P2 complementares: 40 itens x 1 ponto (máx 40), mínimo 12
# P3 específicos: 90 itens x 2 pontos (máx 180), mínimo 54
# Total: 170 itens, 260 pontos, mínimo 78
BLOCOS = {"P1": {"itens": 40, "peso": 1, "minimo": 8},
          "P2": {"itens": 40, "peso": 1, "minimo": 12},
          "P3": {"itens": 90, "peso": 2, "minimo": 54}}

def acertos_minimos_marcando_tudo(bloco: str) -> int:
    """Acertos necessários se marcar todos os itens do bloco."""
    b = BLOCOS[bloco]
    # peso*(2A - n) >= minimo  ->  A >= (minimo/peso + n)/2
    import math
    return math.ceil((b["minimo"] / b["peso"] + b["itens"]) / 2)

def cenario_cgu(incertos: dict, p: float) -> dict:
    """EV e desvio do saldo dos itens incertos marcados, por bloco e total."""
    ev_total, var_total, por_bloco = 0.0, 0.0, {}
    for bloco, n in incertos.items():
        w = BLOCOS[bloco]["peso"]
        ev = n * w * (2 * p - 1)
        var = n * (2 * w) ** 2 * p * (1 - p)
        por_bloco[bloco] = (ev, var ** 0.5)
        ev_total += ev
        var_total += var
    return {"por_bloco": por_bloco, "ev_total": ev_total,
            "desvio_total": var_total ** 0.5}
