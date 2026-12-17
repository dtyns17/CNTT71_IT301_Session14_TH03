"""Module quản lý đơn hàng sản phẩm thông thường.

Cấu trúc dữ liệu:
- self.orders: dict[order_id, order]
- self.customers: dict[phone, dict[order_id, order]]

Nhờ chỉ mục customers, tra cứu một khách hàng không cần duyệt toàn bộ đơn hàng.
"""

import re


PHONE_ERROR = "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"


class OrderBook:
    """Quản lý đơn hàng và chỉ mục đơn hàng theo khách hàng."""

    def __init__(self):
        self.orders = {}
        self.customers = {}
        self.next_order_number = 1

    @staticmethod
    def normalize_phone(phone):
        phone = str(phone).strip()
        if not re.fullmatch(r"0\d{9}", phone):
            raise ValueError(PHONE_ERROR)
        return phone

    @staticmethod
    def parse_items(raw_items):
        """Phân tích chuỗi 'SP001 x2, SP002 x1' thành danh sách sản phẩm."""
        if not isinstance(raw_items, str) or not raw_items.strip():
            raise ValueError("Đơn hàng phải có ít nhất một sản phẩm")

        parsed = []
        seen = set()

        for part in raw_items.split(","):
            line = part.strip()
            match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s*x\s*(\d+)", line, re.IGNORECASE)
            if not match:
                raise ValueError(f"Dòng sản phẩm sai dạng: {line}")

            code = match.group(1).upper()
            quantity = int(match.group(2))

            if not 1 <= quantity <= 10:
                raise ValueError(f"Số lượng phải từ 1 đến 10: {quantity}")

            if code in seen:
                raise ValueError(f"Sản phẩm lặp trong đơn: {code}")

            seen.add(code)
            parsed.append({"code": code, "quantity": quantity})

        return parsed

    def create_order(self, phone, raw_items):
        """Tạo đơn sau khi toàn bộ dữ liệu đã được kiểm tra hợp lệ."""
        normalized_phone = self.normalize_phone(phone)
        items = self.parse_items(raw_items)

        # Chỉ tăng mã đơn sau khi mọi dữ liệu đầu vào hợp lệ.
        order_id = f"DH{self.next_order_number:06d}"
        order = {
            "order_id": order_id,
            "phone": normalized_phone,
            "items": items,
        }

        self.orders[order_id] = order
        self.customers.setdefault(normalized_phone, {})[order_id] = order
        self.next_order_number += 1
        return order

    def lookup_customer(self, phone):
        """Trả về các đơn đang hoạt động và sản phẩm có tổng số lượng cao nhất."""
        normalized_phone = self.normalize_phone(phone)
        customer_orders = self.customers.get(normalized_phone)

        if not customer_orders:
            raise LookupError(f"Khách {normalized_phone} chưa có đơn")

        # Dict giữ thứ tự chèn: khi bằng số lượng, sản phẩm xuất hiện trước thắng.
        totals = {}
        for order in customer_orders.values():
            for item in order["items"]:
                code = item["code"]
                totals[code] = totals.get(code, 0) + item["quantity"]

        highest_quantity = max(totals.values())
        most_purchased = next(
            code for code, quantity in totals.items()
            if quantity == highest_quantity
        )

        return {
            "phone": normalized_phone,
            "order_ids": list(customer_orders.keys()),
            "most_purchased": most_purchased,
            "most_purchased_quantity": highest_quantity,
        }

    def cancel_order(self, order_id):
        """Hủy đơn và cập nhật cả chỉ mục toàn cục lẫn chỉ mục khách hàng."""
        normalized_id = str(order_id).strip().upper()
        order = self.orders.get(normalized_id)

        if order is None:
            raise LookupError(f"Không có đơn {normalized_id}")

        phone = order["phone"]
        del self.orders[normalized_id]
        del self.customers[phone][normalized_id]

        if not self.customers[phone]:
            del self.customers[phone]

        return order

    def __len__(self):
        return len(self.orders)


def make_book():
    """Tạo dữ liệu mẫu gồm ba đơn của hai khách hàng."""
    book = OrderBook()
    book.create_order("0900000001", "SP001 x2, SP002 x1")
    book.create_order("0900000001", "SP001 x3, SP003 x1")
    book.create_order("0900000002", "SP002 x2, SP004 x1")
    return book
