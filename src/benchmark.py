"""Experimentos: genera parejas de cadenas, mide las tres versiones y guarda CSV y gráficas."""
import csv
import os
import random
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lcs_dp import lcs_dp
from lcs_hirschberg import lcs_hirschberg
from lcs_recursivo import lcs_recursivo
from medir import medir

ALFABETO = "ACGT"
SEMILLA = 2026
REPETICIONES = 3
OUT = os.path.join(os.path.dirname(__file__), "..", "resultados")


def pareja(n, rng):
    return ("".join(rng.choice(ALFABETO) for _ in range(n)),
            "".join(rng.choice(ALFABETO) for _ in range(n)))


def mejor_de(func, a, b):
    """Mediana del tiempo de REPETICIONES ejecuciones y memoria pico (medida aparte)."""
    tiempos, picos, res = [], [], None
    for r in range(REPETICIONES):
        res, t, p = medir(func, a, b, memoria=(r == 0))
        tiempos.append(t)
        picos.append(p)
    tiempos.sort()
    return res, tiempos[len(tiempos) // 2], max(picos)


def main():
    os.makedirs(OUT, exist_ok=True)
    rng = random.Random(SEMILLA)
    filas = []

    # Experimento 1: las tres versiones con tamaños pequeños (la A es exponencial)
    for n in [4, 6, 8, 10, 12, 13, 14]:
        a, b = pareja(n, rng)
        cont = [0]
        lcs_recursivo(a, b, cont)          # recuento de llamadas (ejecución aparte)
        rA, tA, mA = medir(lcs_recursivo, a, b)
        rB, tB, mB = mejor_de(lcs_hirschberg, a, b)
        rC, tC, mC = mejor_de(lcs_dp, a, b)
        assert len(rA) == len(rB) == len(rC)
        filas += [("pequeño", n, "A_recursiva", tA, mA, len(rA), cont[0]),
                  ("pequeño", n, "B_hirschberg", tB, mB, len(rB), ""),
                  ("pequeño", n, "C_dp", tC, mC, len(rC), "")]
        print(f"n={n:5d}  A={tA:.4f}s ({cont[0]} llamadas)  B={tB:.4f}s  C={tC:.4f}s  |LCS|={len(rC)}")

    # Experimento 2: cinco parejas de longitud creciente (≥1000) para B y C
    for n in [250, 500, 1000, 2000, 3000]:
        a, b = pareja(n, rng)
        rB, tB, mB = mejor_de(lcs_hirschberg, a, b)
        rC, tC, mC = mejor_de(lcs_dp, a, b)
        assert len(rB) == len(rC)
        filas += [("grande", n, "B_hirschberg", tB, mB, len(rB), ""),
                  ("grande", n, "C_dp", tC, mC, len(rC), "")]
        print(f"n={n:5d}  B={tB:.3f}s {mB/1024:.0f} KiB   C={tC:.3f}s {mC/1024:.0f} KiB   |LCS|={len(rC)}")

    ruta = os.path.join(OUT, "resultados.csv")
    with open(ruta, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["experimento", "n", "version", "tiempo_cpu_s", "memoria_pico_bytes", "long_lcs", "llamadas"])
        w.writerows(filas)
    print("CSV guardado en", os.path.normpath(ruta))

    try:
        import graficas
        graficas.dibujar(ruta, OUT)
    except ImportError:
        print("matplotlib no disponible: se omiten las gráficas")


if __name__ == "__main__":
    main()
