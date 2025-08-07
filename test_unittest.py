import unittest
import funcao_unittest

class testcalculadora(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(funcao_unittest.soma(2, 3),5)

if __name__ == "__main__":
    unittest.main()

    
    
