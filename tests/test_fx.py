import unittest
from fx.quote import compute_quote
from fx.slippage import is_within_slippage


class TestFX(unittest.TestCase):
    def test_quote_calculation(self):
        q = compute_quote(100.0, "usdc", "vnd", mid_rate=25000.0, spread_bps=50.0, fixed_fee=1.0)
        self.assertEqual(q.source_asset, "USDC")
        self.assertEqual(q.dest_asset, "VND")
        self.assertAlmostEqual(q.effective_rate, 24875.0, places=4)
        self.assertAlmostEqual(q.dest_amount, 99.0 * 24875.0, places=2)

    def test_slippage_guard(self):
        self.assertTrue(is_within_slippage(1000.0, 995.0, max_bps=100.0))
        self.assertFalse(is_within_slippage(1000.0, 980.0, max_bps=100.0))


if __name__ == "__main__":
    unittest.main()
