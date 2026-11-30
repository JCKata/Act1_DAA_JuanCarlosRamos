import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ETIQ = {"A_recursiva": "A · Recursiva", "B_hirschberg": "B · Hirschberg (DyV)", "C_dp": "C · PD tabular"}
COLOR = {"A_recursiva": "#c0392b", "B_hirschberg": "#2471a3", "C_dp": "#229954"}


def dibujar(csv_path, out):
    datos = list(csv.DictReader(open(csv_path)))
    fig, ax = plt.subplots(1, 3, figsize=(13, 3.8))
    for v in ETIQ:
        p = [d for d in datos if d["version"] == v and d["experimento"] == "pequeño"]
        ax[0].plot([int(d["n"]) for d in p], [float(d["tiempo_cpu_s"]) for d in p], "o-", color=COLOR[v], label=ETIQ[v])
    ax[0].set_yscale("log"); ax[0].set_title("Tamaños pequeños (escala log)"); ax[0].set_xlabel("n = |a| = |b|"); ax[0].set_ylabel("Tiempo CPU (s)")
    for v in ["B_hirschberg", "C_dp"]:
        g = [d for d in datos if d["version"] == v and d["experimento"] == "grande"]
        n = [int(d["n"]) for d in g]
        ax[1].plot(n, [float(d["tiempo_cpu_s"]) for d in g], "o-", color=COLOR[v], label=ETIQ[v])
        ax[2].plot(n, [int(d["memoria_pico_bytes"]) / 2**20 for d in g], "o-", color=COLOR[v], label=ETIQ[v])
    ax[1].set_title("Tiempo CPU, n ≥ 250"); ax[1].set_xlabel("n"); ax[1].set_ylabel("s")
    ax[2].set_title("Memoria pico, n ≥ 250"); ax[2].set_xlabel("n"); ax[2].set_ylabel("MiB")
    for a in ax:
        a.grid(alpha=.3); a.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "graficas.png"), dpi=150)
    print("Gráficas guardadas en", os.path.normpath(os.path.join(out, "graficas.png")))
