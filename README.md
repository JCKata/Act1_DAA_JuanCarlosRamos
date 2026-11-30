# LCS: recursiva, Hirschberg y programación dinámica

Implementación y comparación de tres algoritmos para la subsecuencia común más larga (LCS):

- `src/lcs_recursivo.py` – Versión A, recursiva directa sin memorización.
- `src/lcs_hirschberg.py` – Versión B, divide y vencerás de Hirschberg.
- `src/lcs_dp.py` – Versión C, programación dinámica tabular.
- `src/benchmark.py` – generación de datos (semilla fija 2026), medición de tiempo y memoria, CSV.
- `src/graficas.py` – gráficas de resultados.
- `tests/test_lcs.py` – juego de pruebas.

## Requisitos

Python ≥ 3.10. `matplotlib` es opcional (solo para las gráficas):

```bash
pip install -r requirements.txt
```

## Ejecución (un único comando)

```bash
python ejecutar.py     # Windows: py ejecutar.py
# o bien, en Linux/macOS:
make
```

Ejecuta los tests y, si pasan, los experimentos. Los resultados se guardan en
`resultados/resultados.csv` y `resultados/graficas.png`.
