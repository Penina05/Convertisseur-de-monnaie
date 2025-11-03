import unittest

# La fonction à tester
def convertisseur_devises(n, m, p):
    if m == "1" and p == "2":
        return n / 1.5
    elif m == "2" and p == "1":
        return n * 1.5
    elif m == "1" and p == "3":
        return n * 2
    elif m == "3" and p == "1":
        return n / 2
    elif m == "2" and p == "3":
        return n * 3
    elif m == "3" and p == "2":
        return n / 3
    else:
        return n  # même devise

# Classe de tests
class TestConvertisseurDevises(unittest.TestCase):
    def test_euro_to_usd(self):
        self.assertAlmostEqual(convertisseur_devises(15, "1", "2"), 10.0)

    def test_usd_to_euro(self):
        self.assertAlmostEqual(convertisseur_devises(10, "2", "1"), 15.0)

    def test_euro_to_cad(self):
        self.assertAlmostEqual(convertisseur_devises(10, "1", "3"), 20.0)

    def test_cad_to_euro(self):
        self.assertAlmostEqual(convertisseur_devises(20, "3", "1"), 10.0)

    def test_usd_to_cad(self):
        self.assertAlmostEqual(convertisseur_devises(5, "2", "3"), 15.0)

    def test_cad_to_usd(self):
        self.assertAlmostEqual(convertisseur_devises(15, "3", "2"), 5.0)

    def test_same_currency(self):
        self.assertAlmostEqual(convertisseur_devises(50, "1", "1"), 50.0)
        self.assertAlmostEqual(convertisseur_devises(50, "2", "2"), 50.0)
        self.assertAlmostEqual(convertisseur_devises(50, "3", "3"), 50.0)

if __name__ == "__main__":
    unittest.main()
