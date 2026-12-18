# An Khang Prescription CLI — IT301 Session 14 TH03

Chương trình quản lý đơn thuốc dạng dòng lệnh, gom đơn theo số điện thoại khách hàng.

## Chức năng
- Tạo đơn thuốc với mã đơn tăng dần dạng `DTxxxx`.
- Kiểm tra số điện thoại, mã thuốc, số lượng và thuốc trùng trong cùng đơn.
- Tra cứu danh sách đơn theo số điện thoại.
- Thống kê thuốc có tổng số lượng mua cao nhất của khách.
- Hủy đơn và cập nhật chỉ mục khách hàng.

## Cấu trúc dữ liệu
- `orders`: lưu thông tin đơn theo mã đơn.
- `by_phone`: ánh xạ số điện thoại sang danh sách mã đơn theo thứ tự tạo.
- `next`: số thứ tự của đơn tiếp theo.

## Chạy chương trình
Yêu cầu Python 3.

```bash
python main.py
```

## Chạy bộ kiểm tra
```bash
python kiem_tra.py
```

Bộ kiểm tra gồm 5 phần: phân tích dòng thuốc, nghiệp vụ tạo/tra cứu/hủy đơn, xử lý thuốc mua nhiều nhất, hiệu năng với dữ liệu lớn và kịch bản chạy CLI.

## Các tệp
- `don_thuoc.py`: các hàm xử lý nghiệp vụ.
- `main.py`: giao diện menu dòng lệnh.
- `kiem_tra.py`: bộ kiểm tra chính thức của bài (giữ nguyên).
- `PHAN_TICH.md`: phân tích input/output, luồng xử lý, cấu trúc dữ liệu và Big-O.

Đề bài và thư mục khởi đầu: [Session 14 — Bài 03](https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-14-thuc-hanh-cli/bai-03).
