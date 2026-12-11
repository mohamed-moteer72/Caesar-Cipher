import unittest
import caesar
class TestCalc(unittest.TestCase):
    def test_encrypt(self):
        self.assertEqual(caesar.Encrypt("Hello World",3),"Khoor Zruog")
    def test_decrypt(self):
        self.assertEqual(caesar.Decrypt("Khoor Zruog",3),"Hello World")
if __name__ == "__main__":
    unittest.main()