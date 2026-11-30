"""Versión C: LCS mediante programación dinámica tabular (bottom-up).

L[i][j] = longitud de la LCS de a[:i] y b[:j]. La tabla se rellena por filas,
de arriba abajo y de izquierda a derecha; después se reconstruye la
subsecuencia recorriendo la tabla desde L[m][n] hasta el origen.
Tiempo: Θ(m·n). Espacio: Θ(m·n).
"""


def tabla_lcs(a: str, b: str) -> list[list[int]]:
    m, n = len(a), len(b)
    L = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        ai = a[i - 1]
        fila, previa = L[i], L[i - 1]
        for j in range(1, n + 1):
            if ai == b[j - 1]:
                fila[j] = previa[j - 1] + 1
            else:
                fila[j] = previa[j] if previa[j] >= fila[j - 1] else fila[j - 1]
    return L


def lcs_dp(a: str, b: str) -> str:
    L = tabla_lcs(a, b)
    i, j = len(a), len(b)
    res = []
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            res.append(a[i - 1])
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(res))
