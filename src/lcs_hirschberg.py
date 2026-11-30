"""Versión B: LCS con el algoritmo divide y vencerás de Hirschberg (1975).

Divide: se parte la cadena a por la mitad (a1, a2).
        Con dos pasadas de PD en espacio lineal se obtiene, para cada corte k de b,
        la longitud de LCS(a1, b[:k]) (pasada hacia delante) y la de
        LCS(a2, b[k:]) (pasada hacia atrás sobre las cadenas invertidas).
        Se elige el k que maximiza la suma.
Vence:  se resuelven recursivamente LCS(a1, b[:k]) y LCS(a2, b[k:]).
Combina: se concatenan ambas soluciones.
Tiempo: Θ(m·n) (≈ 2·m·n operaciones). Espacio: Θ(m + n).
"""


def _ultima_fila(a: str, b: str) -> list[int]:
    """Última fila de la tabla LCS de a y b usando solo dos filas: O(len(b)) espacio."""
    previa = [0] * (len(b) + 1)
    for ai in a:
        actual = [0] * (len(b) + 1)
        for j, bj in enumerate(b, start=1):
            if ai == bj:
                actual[j] = previa[j - 1] + 1
            else:
                actual[j] = previa[j] if previa[j] >= actual[j - 1] else actual[j - 1]
        previa = actual
    return previa


def lcs_hirschberg(a: str, b: str) -> str:
    m, n = len(a), len(b)
    # Casos base (problemas triviales)
    if m == 0 or n == 0:
        return ""
    if m == 1:
        return a if a in b else ""
    # Divide
    mitad = m // 2
    a1, a2 = a[:mitad], a[mitad:]
    izq = _ultima_fila(a1, b)
    der = _ultima_fila(a2[::-1], b[::-1])
    mejor_k, mejor = 0, -1
    for k in range(n + 1):
        v = izq[k] + der[n - k]
        if v > mejor:
            mejor, mejor_k = v, k
    # Vence y combina
    return lcs_hirschberg(a1, b[:mejor_k]) + lcs_hirschberg(a2, b[mejor_k:])
