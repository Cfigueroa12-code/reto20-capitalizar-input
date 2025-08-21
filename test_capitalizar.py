import unittest
from test_capitalizar import capitalizar_titulo

class TestCapitalizarTitulo(unittest.TestCase):
    def test_capitalizar_simple(self):
        self.assertEqual(capitalizar_titulo("hola mundo"), "Hola Mundo")

    def test_varias_palabras(self):
        self.assertEqual(capitalizar_titulo("hola mundo de python"), "Hola Mundo De Python")

    def test_mayusculas_y_minusculas(self):
        self.assertEqual(capitalizar_titulo("hOlA mUnDo"), "Hola Mundo")

if __name__ == "__main__":
    unittest.main()
