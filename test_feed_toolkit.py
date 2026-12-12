import unittest
from decimal import Decimal
from feed_toolkit import process

class FeedTests(unittest.TestCase):
    def test_markup(self):
        rows = [{"sku":"A1","title":"Demo","cost":"100","stock":"2"}]
        self.assertEqual(list(process(rows, Decimal("35")))[0]["price"], "135.00")

    def test_duplicate(self):
        row = {"sku":"A1","cost":"100","stock":"2"}
        with self.assertRaises(ValueError):
            list(process([row,row], Decimal("35")))

    def test_negative_stock(self):
        with self.assertRaises(ValueError):
            list(process([{"sku":"A1","cost":"100","stock":"-1"}], Decimal("35")))

if __name__ == "__main__":
    unittest.main()
