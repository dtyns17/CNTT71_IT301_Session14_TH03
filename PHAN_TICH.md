# Phân tích và thiết kế: An Khang Prescription CLI

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Tạo đơn | Số điện thoại; chuỗi thuốc dạng `MÃ xSỐ_LƯỢNG`, phân cách bằng dấu phẩy | Mã đơn `DTxxxx` tăng dần | Số điện thoại sai; dòng thuốc sai; thuốc trùng. Không tạo đơn và không tăng mã |
| Tra cứu - danh sách | Số điện thoại khách | Các mã đơn còn hoạt động theo thứ tự tạo | `Khách <số> chưa có đơn` |
| Tra cứu - thống kê | Số điện thoại khách | Mã thuốc có tổng số lượng cao nhất và tổng số lượng | Khách chưa có đơn; nếu hòa chọn thuốc xuất hiện trước |
| Hủy đơn | Mã đơn | Số điện thoại khách sở hữu đơn | `Không có đơn <MÃ>` |
| Thoát | Lựa chọn 4 | Thông báo số đơn còn lại và kết thúc | Lựa chọn ngoài 1-4 được báo lỗi, menu tiếp tục |

### Quy tắc xác thực
- Số điện thoại: bỏ toàn bộ khoảng trắng, sau đó phải đúng 10 chữ số ASCII và bắt đầu bằng `0`.
- Mã thuốc: 2-8 ký tự chữ/số; chuẩn hóa thành chữ hoa để không phân biệt hoa thường.
- Số lượng: số nguyên từ 1 đến 10.
- Mỗi mã thuốc chỉ được xuất hiện một lần trong một đơn.
- Mỗi lỗi dữ liệu dùng đúng thông báo mà đề bài yêu cầu.

## 2. Cấu trúc dữ liệu

Sổ đơn có ba khóa:

- `orders`: dict ánh xạ mã đơn sang thông tin đơn, gồm số điện thoại và danh sách `(mã thuốc, số lượng)`.
- `by_phone`: dict ánh xạ số điện thoại sang list mã đơn. List giữ thứ tự tạo đơn.
- `next`: số thứ tự sẽ cấp cho đơn hợp lệ tiếp theo.

Ví dụ sau khi nạp dữ liệu mẫu:

```python
orders = {
    "DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]},
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]},
}
by_phone = {
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"],
}
next = 4
```

Khi phân tích một đơn, `set` lưu những mã thuốc đã gặp. Tra cứu set trung bình O(1), giúp phát hiện trùng lặp kể cả khi mã đầu vào khác kiểu chữ.

## 3. Luồng xử lý

### Tạo đơn
1. Bỏ khoảng trắng số điện thoại và xác thực định dạng.
2. Tách chuỗi thuốc theo dấu phẩy.
3. Với từng dòng: kiểm tra biểu thức định dạng, chuẩn hóa mã, kiểm tra số lượng và mã trùng bằng set.
4. Chỉ khi toàn bộ dữ liệu hợp lệ mới lấy `next` làm mã đơn.
5. Ghi đơn vào `orders`, thêm mã vào list `by_phone[phone]`, sau đó tăng `next`.

### Tra cứu
1. Chuẩn hóa số điện thoại.
2. Lấy trực tiếp list mã đơn từ `by_phone`; không quét dict `orders`.
3. Với thống kê, duyệt các đơn của khách đó và cộng số lượng vào dict tổng.
4. Duyệt dict tổng theo thứ tự chèn; chỉ thay kết quả khi tổng mới lớn hơn, do đó trường hợp hòa giữ thuốc xuất hiện trước.

### Hủy đơn
1. Chuẩn hóa mã đơn thành chữ hoa.
2. Tìm đơn trong `orders`; không có thì báo lỗi.
3. Xóa khỏi `orders` và xóa mã khỏi list của khách trong `by_phone`.
4. Nếu list của khách rỗng, xóa luôn khóa số điện thoại.

## 4. Hai dict sau từng thao tác của kịch bản mẫu

Ký hiệu `O` là dict `orders`, `P` là dict `by_phone`.

| Thao tác | O (đơn theo mã) | P (mã đơn theo khách) |
|---|---|---|
| Nạp sổ mẫu | DT0001: 0912345678 / PARA×2,VITC×1; DT0002: 0987654321 / AMOX×1; DT0003: 0912345678 / VITC×3 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002] |
| Tra cứu danh sách 0912345678 | Không đổi | Không đổi |
| Tra thuốc mua nhiều nhất của 0912345678 | Không đổi; VITC có tổng 4 | Không đổi |
| Tạo đơn lỗi do thuốc PARA lặp | Không đổi | Không đổi |
| Tạo đơn lỗi do thiếu ký hiệu x | Không đổi | Không đổi |
| Tạo đơn hợp lệ cho 0987654321: AMOX×2 | Thêm DT0004: 0987654321 / AMOX×2 | 0912345678: [DT0001, DT0003]; 0987654321: [DT0002, DT0004] |
| Tra cứu khách 0900000000 | Không đổi | Không đổi |
| Hủy DT0001 | Xóa DT0001; còn DT0002, DT0003, DT0004 | 0912345678: [DT0003]; 0987654321: [DT0002, DT0004] |
| Hủy DT0009 không tồn tại | Không đổi | Không đổi |
| Tra cứu danh sách 0912345678 | Không đổi | Không đổi; kết quả [DT0003] |
| Thoát | Còn 3 đơn: DT0002, DT0003, DT0004 | Không đổi |

## 5. Vì sao chỉ tạo mã sau khi kiểm tra dữ liệu?

Nếu tăng `next` trước khi kiểm tra số điện thoại và từng dòng thuốc, một đơn sai sẽ làm mất số thứ tự. Ví dụ đơn lỗi có thể lấy DT0004 nhưng không được lưu, khiến đơn hợp lệ tiếp theo thành DT0005. Điều này vi phạm yêu cầu mã đơn liên tục. Vì vậy chương trình chỉ đọc và tăng `next` sau khi toàn bộ dữ liệu đã hợp lệ.

## 6. Phân tích Big-O

Gọi:
- `N`: tổng số đơn đang lưu.
- `k`: số dòng thuốc của đơn mới.
- `m`: số đơn của khách được tra cứu.
- `p`: tổng số dòng thuốc trong các đơn của khách.

| Thao tác | Độ phức tạp trung bình | Giải thích |
|---|---:|---|
| Phân tích và phát hiện thuốc trùng | O(k) | Duyệt k dòng, tra cứu set trung bình O(1) |
| Tạo đơn | O(k) | Xác thực k dòng; cập nhật dict/list trung bình O(1) |
| Lấy danh sách mã đơn của khách | O(1) để tìm khách, O(m) để sao chép list trả về | Truy cập trực tiếp qua `by_phone`, không duyệt N đơn |
| Thống kê thuốc mua nhiều nhất | O(p) | Chỉ duyệt các dòng thuốc thuộc m đơn của khách |
| Hủy đơn | O(m) | Tìm và xóa mã trong list của khách; xóa dict trung bình O(1) |

Nếu dùng list toàn cục, mỗi lần tìm đơn của một khách phải duyệt O(N). Với chỉ mục `by_phone`, việc tìm đúng nhóm đơn là O(1) trung bình; công việc còn lại chỉ phụ thuộc dữ liệu của khách đó.
