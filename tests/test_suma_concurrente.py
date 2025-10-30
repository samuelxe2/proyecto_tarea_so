# tests/test_suma_concurrente.py
import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.suma_concurrente import suma_concurrente

class TestSumaConcurrente(unittest.TestCase):
    
    def test_suma_basica(self):
        """Test básico de suma concurrente"""
        resultado = suma_concurrente(100, 4)
        self.assertTrue(resultado['coinciden'])
        self.assertEqual(resultado['suma_total'], resultado['suma_nativa'])
    
    def test_validacion_multiplo(self):
        """Test que verifica la validación de múltiplos"""
        with self.assertRaises(ValueError):
            suma_concurrente(100, 3)  # 100 no es múltiplo de 3
    
    def test_diferentes_hilos(self):
        """Test con diferentes números de hilos"""
        for n in [1, 2, 4, 5]:
            resultado = suma_concurrente(100, n)
            self.assertTrue(resultado['coinciden'])

if __name__ == '__main__':
    unittest.main()