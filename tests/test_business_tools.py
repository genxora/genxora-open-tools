import unittest
from decimal import Decimal
from business_tools import profit, convert_currency, inventory_value
from catalog_io import clean_catalog

class ToolsTests(unittest.TestCase):
    def test_profit(self):
        self.assertEqual(profit(100, 60, 10)["profit"], Decimal(30))
    def test_conversion(self):
        self.assertEqual(convert_currency(10, "3.75"), Decimal("37.50"))
    def test_inventory(self):
        self.assertEqual(inventory_value([{"cost": "2.50", "stock": 4}]), Decimal(10))
    def test_clean(self):
        self.assertEqual(clean_catalog([{" SKU ": " A "}]), [{"sku": "A"}])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            convert_currency(10, -1)
