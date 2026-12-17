# PHÂN TÍCH BÀI TẬP – QUẢN LÝ ĐƠN HÀNG

> Phiên bản học tập sử dụng đơn hàng sản phẩm thông thường, tập trung vào cấu trúc dữ liệu `dict`, `set`, xử lý chuỗi và phân tích độ phức tạp.

## 1. Input / Output

### Input
- Số điện thoại khách hàng: sau khi bỏ khoảng trắng, phải gồm 10 chữ số và bắt đầu bằng `0`.
- Danh sách sản phẩm: các phần tử cách nhau bởi dấu phẩy, theo dạng `MÃ xSỐ_LƯỢNG`.
- Mã sản phẩm: từ 2 đến 8 ký tự chữ hoặc số; không phân biệt chữ hoa/chữ thường.
- Số lượng mỗi sản phẩm: từ 1 đến 10.
- Mã đơn hàng: người dùng nhập khi muốn hủy đơn.

### Output
- Tạo đơn: mã đơn mới nếu dữ liệu hợp lệ.
- Tra cứu: danh sách mã đơn đang hoạt động và sản phẩm có tổng số lượng cao nhất.
- Hủy đơn: thông báo hủy thành công hoặc lỗi nếu mã đơn không tồn tại.
- Dữ liệu không hợp lệ: thông báo lỗi tương ứng.

## 2. Cấu trúc dữ liệu

### `orders`
Dictionary lưu toàn bộ đơn đang hoạt động:

```python
orders = {
    "DH000001": {
        "order_id": "DH000001",
        "phone": "0901234567",
        "items": [
            {"code": "SP001", "quantity": 2}
        ]
    }
}
```

Tra cứu đơn theo mã trung bình là O(1).

### `customers`
Dictionary lập chỉ mục đơn hàng theo số điện thoại:

```python
customers = {
    "0901234567": {
        "DH000001": order_object,
        "DH000002": order_object
    }
}
```

Nhờ chỉ mục này, chương trình chỉ duyệt các đơn của khách hàng đang tra cứu, không duyệt toàn bộ `orders`.

### `set`
Trong `parse_items`, một `set` lưu các mã sản phẩm đã xuất hiện trong đơn. Trước khi thêm sản phẩm, chương trình kiểm tra mã đã tồn tại hay chưa để phát hiện trùng lặp. Mã được chuyển thành chữ hoa trước khi kiểm tra.

## 3. Luồng xử lý

### Tạo đơn
1. Chuẩn hóa và kiểm tra số điện thoại.
2. Tách chuỗi sản phẩm bằng dấu phẩy.
3. Kiểm tra định dạng, mã sản phẩm và số lượng.
4. Dùng `set` phát hiện mã trùng.
5. Chỉ sau khi tất cả dữ liệu hợp lệ mới cấp mã đơn.
6. Lưu đơn vào `orders` và `customers`.

Nếu dữ liệu không hợp lệ, mã đơn kế tiếp không bị thay đổi.

### Tra cứu khách hàng
1. Chuẩn hóa số điện thoại.
2. Lấy trực tiếp nhóm đơn từ `customers`.
3. Duyệt các sản phẩm trong những đơn còn hoạt động.
4. Cộng tổng số lượng theo mã sản phẩm.
5. Chọn sản phẩm có tổng số lượng cao nhất.

Nếu có nhiều sản phẩm bằng số lượng, sản phẩm được gặp trước sẽ được chọn.

### Hủy đơn
1. Tìm đơn trong `orders`.
2. Xóa đơn khỏi `orders`.
3. Xóa đơn khỏi nhóm tương ứng trong `customers`.
4. Nếu khách không còn đơn nào, xóa khóa số điện thoại khỏi `customers`.

## 4. Phân tích độ phức tạp

Ký hiệu:
- `k`: số sản phẩm trong đơn mới.
- `m`: số đơn của khách hàng được tra cứu.
- `p`: tổng số dòng sản phẩm trong `m` đơn.
- `N`: tổng số đơn trong hệ thống.

| Thao tác | Độ phức tạp trung bình | Giải thích |
|---|---:|---|
| Kiểm tra mã sản phẩm trùng | O(k) | Duyệt danh sách và tra cứu `set` |
| Tạo đơn | O(k) | Kiểm tra sản phẩm và cập nhật hai dict |
| Tìm khách hàng | O(1) | Truy cập trực tiếp bằng khóa dict |
| Tra cứu thống kê | O(p) | Chỉ duyệt sản phẩm thuộc đơn của khách |
| Hủy đơn | O(1) trung bình | Tra cứu và xóa bằng khóa dict |

Điểm quan trọng: tra cứu khách hàng không phải O(N). Phần thống kê phụ thuộc vào số đơn và số sản phẩm của chính khách hàng đó.

## 5. Kiểm thử

Chạy:

```bash
python kiem_tra.py
```

Bộ kiểm thử bao gồm:
- Số điện thoại hợp lệ và không hợp lệ.
- Mã sản phẩm không phân biệt hoa/thường.
- Mã sản phẩm trùng.
- Dòng sản phẩm sai định dạng.
- Số lượng bằng 0 hoặc lớn hơn 10.
- Dòng trống do dấu phẩy thừa.
- Đơn không hợp lệ không làm mất mã đơn.
- Trường hợp hòa số lượng sản phẩm.
- Hủy đơn, hủy đơn đã hủy và hủy hết đơn của khách.
- Dữ liệu mẫu.
- 30.000 đơn, 3.000 khách hàng và 3.000 lượt tra cứu.

Thời gian kiểm thử phụ thuộc cấu hình máy. Bài kiểm thử hiệu năng đặt ngưỡng 3 giây theo yêu cầu bài thực hành.

## 6. Chạy chương trình

```bash
python main.py
```

Chương trình nạp sẵn ba đơn mẫu để có thể thử tra cứu ngay.
