import unittest
from catalog_validator import validate

class ValidatorTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate([dict(sku="A", name="Cable", price="2.50", stock="4")]), [])
    def test_duplicate(self):
        row = dict(sku="A", name="Cable", price="2", stock="4")
        self.assertEqual(validate([row, row])[0]["message"], "Duplicate SKU")
    def test_invalid(self):
        self.assertEqual(len(validate([dict(sku="", name="", price="NaN", stock="1.5")])), 4)

if __name__ == "__main__":
    unittest.main()
