PY ?= python3

all:
	$(PY) ejecutar.py

test:
	$(PY) -m unittest discover -s tests -v

bench:
	$(PY) src/benchmark.py

clean:
	rm -rf resultados/* src/__pycache__ tests/__pycache__