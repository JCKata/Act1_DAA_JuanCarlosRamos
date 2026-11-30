import os
import random
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from lcs_dp import lcs_dp
from lcs_hirschberg import lcs_hirschberg
from lcs_recursivo import lcs_recursivo


def es_subsecuencia(s, t):
    it = iter(t)
    return all(c in it for c in s)


class TestLCS(unittest.TestCase):
    VERSIONES = (lcs_recursivo, lcs_hirschberg, lcs_dp)

    def comprobar(self, a, b, longitud):
        for f in self.VERSIONES:
            r = f(a, b)
            self.assertEqual(len(r), longitud, f.__name__)
            self.assertTrue(es_subsecuencia(r, a) and es_subsecuencia(r, b), f.__name__)

    def test_casos_limite(self):
        self.comprobar("", "", 0)
        self.comprobar("ABC", "", 0)
        self.comprobar("ABC", "XYZ", 0)
        self.comprobar("ABC", "ABC", 3)
        self.comprobar("A", "A", 1)

    def test_clasicos(self):
        self.comprobar("ABCBDAB", "BDCABA", 4)
        self.comprobar("AGGTAB", "GXTXAYB", 4)

    def test_aleatorios_contra_recursiva(self):
        rng = random.Random(1)
        for _ in range(200):
            a = "".join(rng.choice("ACGT") for _ in range(rng.randint(0, 9)))
            b = "".join(rng.choice("ACGT") for _ in range(rng.randint(0, 9)))
            self.comprobar(a, b, len(lcs_recursivo(a, b)))

    def test_tema3_entrenamiento(self):
        a = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"
        b = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"
        self.assertEqual(len(lcs_dp(a, b)), 20)
        self.assertEqual(len(lcs_hirschberg(a, b)), 20)


if __name__ == "__main__":
    unittest.main()

