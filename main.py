"""Giao diện dòng lệnh cho chương trình quản lý đơn hàng."""

from don_hang import make_book


def print_menu():
    print("\n========== QUẢN LÝ ĐƠN HÀNG ==========")
    print("1. Tạo đơn hàng")
    print("2. Tra cứu khách hàng")
    print("3. Hủy đơn hàng")
    print("0. Thoát")


def run():
    book = make_book()
    print("Đã nạp dữ liệu mẫu.")

    while True:
        print_menu()
        choice = input("Chọn chức năng: ").strip()

        try:
            if choice == "1":
                phone = input("Nhập số điện thoại khách hàng: ")
                raw_items = input("Nhập sản phẩm (VD: SP001 x2, SP002 x1): ")
                order = book.create_order(phone, raw_items)
                print(f"Tạo đơn thành công: {order['order_id']}")

            elif choice == "2":
                phone = input("Nhập số điện thoại cần tra cứu: ")
                result = book.lookup_customer(phone)
                print(f"Khách hàng: {result['phone']}")
                print("Các đơn đang hoạt động:", ", ".join(result["order_ids"]))
                print(
                    "Sản phẩm có tổng số lượng cao nhất:",
                    f"{result['most_purchased']} "
                    f"({result['most_purchased_quantity']} sản phẩm)"
                )

            elif choice == "3":
                order_id = input("Nhập mã đơn cần hủy: ")
                cancelled = book.cancel_order(order_id)
                print(f"Đã hủy đơn {cancelled['order_id']}.")

            elif choice == "0":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

        except (ValueError, LookupError) as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    run()
