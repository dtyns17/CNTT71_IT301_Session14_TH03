"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang."""

import re


PHONE_ERROR = "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0"


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _normalize_phone(phone_text):
    """Bỏ mọi khoảng trắng và xác thực số điện thoại."""
    phone = "".join(str(phone_text).split())
    if re.fullmatch(r"0[0-9]{9}", phone) is None:
        raise ValueError(PHONE_ERROR)
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu 'PARA x2, VITC x1'."""
    parsed = []
    seen = set()

    for part in str(text).split(","):
        line = part.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s*[xX]\s*([0-9]+)", line)
        if match is None:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        medicine = match.group(1).upper()
        quantity = int(match.group(2))
        if not 1 <= quantity <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")

        seen.add(medicine)
        parsed.append((medicine, quantity))

    return parsed


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = _normalize_phone(phone_text)
    items = parse_items(items_text)

    # Chỉ cấp mã sau khi mọi dữ liệu đã hợp lệ.
    order_id = f"DT{book['next']:04d}"
    order = {"phone": phone, "items": items}

    book["orders"][order_id] = order
    book["by_phone"].setdefault(phone, []).append(order_id)
    book["next"] += 1
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _normalize_phone(phone_text)
    order_ids = book["by_phone"].get(phone, [])
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    phone = _normalize_phone(phone_text)
    order_ids = book["by_phone"].get(phone, [])
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")

    totals = {}
    for order_id in order_ids:
        for medicine, quantity in book["orders"][order_id]["items"]:
            totals[medicine] = totals.get(medicine, 0) + quantity

    best_medicine = None
    best_quantity = -1
    for medicine, quantity in totals.items():
        if quantity > best_quantity:
            best_medicine = medicine
            best_quantity = quantity

    return best_medicine, best_quantity


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = str(order_text).strip().upper()
    order = book["orders"].get(order_id)
    if order is None:
        raise ValueError(f"Không có đơn {order_id}")

    phone = order["phone"]
    del book["orders"][order_id]
    book["by_phone"][phone].remove(order_id)
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]
    return phone
