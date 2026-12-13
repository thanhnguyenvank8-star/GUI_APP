# Thành Mốc – Dự án quản lý quán cơm bằng Tkinter

## 1. Giới thiệu
Thành Mốc là chương trình gọi món đơn giản cho quán cơm gia đình, được xây dựng
bằng Python và Tkinter, phục vụ nội dung học **5.1. Lập trình giao diện GUI cơ bản bằng Tkinter**.
Giao diện tối giản, sử dụng trắng, đen và xám.

## 2. Cấu trúc thư mục
```text
Thanh_Moc_Quan_Com/
├── .gitignore
├── app.py
├── data.py
├── trang_nhap.py
├── trang_menu.py
└── README.md
```

- app.py: Tạo cửa sổ chính và điều hướng giữa các trang.
- data.py: Lưu thực đơn, giá món, phụ thu và phương thức thanh toán.
- trang_nhap.py: Nhập tên khách hàng, số bàn và kiểm tra dữ liệu.
- trang_menu.py: Chọn món, giỏ hàng, tính tiền và xuất hóa đơn.
- README.md: Mô tả và hướng dẫn chạy dự án.
- .gitignore: Quy định các tệp và thư mục Git không cần theo dõi.

## 3. Chức năng
1. Nhập thông tin khách hàng.
2. Chọn danh mục và món ăn.
3. Chọn số lượng, ghi chú món.
4. Thêm món vào giỏ hàng.
5. Giảm số lượng hoặc xóa món.
6. Chọn ăn tại quán hoặc mang về.
7. Tự động tính tiền và phụ thu mang về.
8. Chọn phương thức thanh toán.
9. Xuất hóa đơn thành tệp `.txt`.

## 4. Công nghệ
- Python 3.
- Tkinter và ttk.
- `datetime` để lấy thời gian lập hóa đơn.

Không cần cài thêm thư viện bên ngoài. Tkinter thường được tích hợp cùng Python.

## 5. Cách chạy
Mở CMD hoặc Terminal tại thư mục dự án, chạy:
```bash
python app.py
```

## 6. Hướng dẫn sử dụng
1. Chạy chương trình.
2. Nhập tên khách hàng và số bàn. Nếu mang về, nhập số bàn là `0`.
3. Nhấn **VÀO THỰC ĐƠN**.
4. Chọn danh mục, món ăn và số lượng.
5. Có thể nhập ghi chú rồi nhấn **THÊM VÀO ĐƠN**.
6. Chọn một dòng trong giỏ hàng để giảm số lượng hoặc xóa món.
7. Chọn hình thức phục vụ và phương thức thanh toán.
8. Nhấn **THANH TOÁN VÀ XUẤT HÓA ĐƠN**.
9. Hóa đơn được lưu trong thư mục chạy chương trình với tên bắt đầu bằng `hoa_don_ban_`.

## 7. Kiến thức Tkinter sử dụng
- `Tk`, `Frame`, `Label`, `Entry`, `Button`.
- `ttk.Combobox`, `ttk.Treeview`.
- `Spinbox`, `StringVar`.
- `pack()` và `grid()` để sắp xếp giao diện.
- `bind()` và `command` để xử lý sự kiện.
- `messagebox` để hiển thị thông báo.

## 8. Phạm vi dự án
Đây là sản phẩm học tập GUI cơ bản. Thực đơn được khai báo trong `data.py`;
hóa đơn được lưu dưới dạng tệp văn bản. Chương trình chưa sử dụng cơ sở dữ liệu
hoặc thanh toán trực tuyến.


