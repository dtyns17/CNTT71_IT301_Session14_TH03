"""Bộ kiểm thử tự động cho chương trình quản lý đơn hàng."""

import time
import unittest

from don_hang import OrderBook, make_book, PHONE_ERROR


class TestOrderBook(unittest.TestCase):

    def setUp(self):
        self.book = OrderBook()

    def test_create_and_lookup(self):
        order = self.book.create_order(" 0901234567 ", "sp01 x2, SP02 x1")
        self.assertEqual(order["order_id"], "DH000001")
        result = self.book.lookup_customer("0901234567")
        self.assertEqual(result["order_ids"], ["DH000001"])
        self.assertEqual(result["most_purchased"], "SP01")
        self.assertEqual(result["most_purchased_quantity"], 2)

    def test_phone_validation(self):
        for phone in ("901234567", "090123456", "09012345678", "abcdefghij"):
            with self.subTest(phone=phone):
                with self.assertRaisesRegex(ValueError, PHONE_ERROR):
                    self.book.create_order(phone, "SP01 x1")

    def test_case_insensitive_duplicate(self):
        with self.assertRaisesRegex(ValueError, "Sản phẩm lặp trong đơn: SP01"):
            self.book.create_order("0901234567", "sp01 x1, SP01 x2")

    def test_invalid_lines(self):
        invalid_inputs = (
            "SP001 2",
            "A x1",
            "SP@01 x1",
            "SP001 x0",
            "SP001 x11",
            "SP001 x1,",
            ",SP001 x1",
        )
        for raw in invalid_inputs:
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    self.book.create_order("0901234567", raw)

    def test_invalid_order_does_not_consume_id(self):
        with self.assertRaises(ValueError):
            self.book.create_order("0901234567", "SP001 x0")
        order = self.book.create_order("0901234567", "SP001 x1")
        self.assertEqual(order["order_id"], "DH000001")

    def test_tie_uses_first_seen_product(self):
        self.book.create_order("0901234567", "SP02 x2, SP01 x2")
        result = self.book.lookup_customer("0901234567")
        self.assertEqual(result["most_purchased"], "SP02")

    def test_cancel_order_updates_customer_index(self):
        first = self.book.create_order("0901234567", "SP01 x2")
        second = self.book.create_order("0901234567", "SP02 x1")
        self.book.cancel_order(first["order_id"])
        result = self.book.lookup_customer("0901234567")
        self.assertEqual(result["order_ids"], [second["order_id"]])
        self.assertEqual(result["most_purchased"], "SP02")

    def test_cancel_all_orders_removes_customer(self):
        order = self.book.create_order("0901234567", "SP01 x1")
        self.book.cancel_order(order["order_id"])
        with self.assertRaisesRegex(LookupError, "Khách 0901234567 chưa có đơn"):
            self.book.lookup_customer("0901234567")

    def test_cancel_missing_or_already_cancelled_order(self):
        order = self.book.create_order("0901234567", "SP01 x1")
        self.book.cancel_order(order["order_id"])
        with self.assertRaisesRegex(LookupError, "Không có đơn DH000001"):
            self.book.cancel_order(order["order_id"])

    def test_seed_data(self):
        book = make_book()
        self.assertEqual(len(book), 3)
        result = book.lookup_customer("0900000001")
        self.assertEqual(len(result["order_ids"]), 2)
        self.assertEqual(result["most_purchased"], "SP001")

    def test_large_dataset_and_indexed_lookup(self):
        """30.000 đơn, 3.000 khách và 3.000 lượt tra cứu."""
        book = OrderBook()
        customer_count = 3000
        orders_per_customer = 10

        for customer_index in range(customer_count):
            phone = f"0{customer_index:09d}"
            for _ in range(orders_per_customer):
                book.create_order(phone, "SP001 x2, SP002 x1")

        start = time.perf_counter()
        for customer_index in range(customer_count):
            phone = f"0{customer_index:09d}"
            result = book.lookup_customer(phone)
            self.assertEqual(len(result["order_ids"]), orders_per_customer)
        elapsed = time.perf_counter() - start

        self.assertEqual(len(book), 30000)
        print(f"\n3.000 lượt tra cứu trên 30.000 đơn: {elapsed:.3f} giây")
        self.assertLess(elapsed, 3.0, "Tra cứu vượt quá giới hạn 3 giây")


if __name__ == "__main__":
    unittest.main(verbosity=2)
