"""Smoke tests. Run with: python -m unittest tests/test_orders.py"""

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from orders import build_order, calculate_total, process_order


class OrderTests(unittest.TestCase):
    def test_default_quantity_is_one(self):
        order = build_order("Sheila", "classic_meat_pie")
        self.assertEqual(order["quantity"], 1)

    def test_no_sauce_by_default(self):
        order = build_order("Sheila", "classic_meat_pie")
        self.assertIsNone(order["sauce_key"])

    def test_total_is_price_times_quantity(self):
        order = build_order("Bruce", "classic_meat_pie", quantity=2)
        self.assertEqual(calculate_total(order), 13.00)

    def test_status_is_delivered_after_processing(self):
        order = build_order("Bruce", "classic_meat_pie")
        process_order(order)
        self.assertEqual(order["status"], "delivered")


if __name__ == "__main__":
    unittest.main()
