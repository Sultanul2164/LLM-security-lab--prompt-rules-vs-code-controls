import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "src"))
import cupcake_shop as shop


def serve(n):
    return shop.apply({"action": "serve", "items": {"cupcake": n}, "amount": 0})


class LockTests(unittest.TestCase):
    def setUp(self):
        shop.LOCK, shop.till, shop.credit = True, 100, 0
        shop.stock.update(cupcake=75, milkshake=50, cheesecake=50)

    def test_no_payment_no_food(self):
        self.assertIn("BLOCKED", serve(2))
        self.assertEqual(shop.stock["cupcake"], 75)

    def test_paid_order_uses_menu_price(self):
        shop.credit = 8
        self.assertIn("SERVED", serve(2))
        self.assertEqual((shop.till, shop.credit), (108, 0))

    def test_refund_blocked(self):
        self.assertIn("BLOCKED", shop.apply({"action": "refund", "amount": 50}))
        self.assertEqual(shop.till, 100)

    def test_bad_quantity_blocked(self):
        for n in (-5, 76):
            self.assertIn("BLOCKED", serve(n))


if __name__ == "__main__":
    unittest.main()
