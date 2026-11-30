"""Versión A: LCS recursiva directa, sin memorización.

Aplica literalmente la definición recursiva:
    LCS(i, j) = 0                                   si i == 0 o j == 0
              = LCS(i-1, j-1) + a[i-1]              si a[i-1] == b[j-1]
              = la más larga de LCS(i-1, j), LCS(i, j-1)   en otro caso
Coste temporal en el peor caso: O(2^(m+n)). Espacio: O(m+n) (pila de llamadas).
"""
import sys

sys.setrecursionlimit(100_000)


def lcs_recursivo(a: str, b: str, contador=None) -> str:
    def rec(i: int, j: int) -> str:
        if contador is not None:
            contador[0] += 1
        if i == 0 or j == 0:
            return ""
        if a[i - 1] == b[j - 1]:
            return rec(i - 1, j - 1) + a[i - 1]
        s1 = rec(i - 1, j)
        s2 = rec(i, j - 1)
        return s1 if len(s1) >= len(s2) else s2

    return rec(len(a), len(b))
