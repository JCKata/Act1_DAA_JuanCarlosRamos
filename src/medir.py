"""Medición de tiempo de CPU y memoria pico de una función.

- Tiempo: time.process_time() mide tiempo de CPU, pero en Windows su resolución
  es de unos 15,6 ms. Para que las ejecuciones muy cortas no salgan como 0, la
  función se repite hasta acumular al menos MIN_TOTAL segundos y se divide entre
  el número de repeticiones.
- Memoria: se mide en una ejecución separada, porque tracemalloc intercepta cada
  reserva de memoria y falsea (multiplica) el tiempo de CPU.
"""
import gc
import time
import tracemalloc

MIN_TOTAL = 0.2  


def medir(func, *args, memoria=True):
    gc.collect()
    repeticiones = 0
    t0 = time.process_time()
    while True:
        resultado = func(*args)
        repeticiones += 1
        total = time.process_time() - t0
        if total >= MIN_TOTAL:
            break
    t = total / repeticiones
    pico = 0
    if memoria:
        gc.collect()
        tracemalloc.start()
        func(*args)
        _, pico = tracemalloc.get_traced_memory()
        tracemalloc.stop()
    return resultado, t, pico