# Du lieu thuc don cua quan com Thanh Moc.

THUC_DON = {
    "Cơm phần": {
        "Cơm sườn": 35000,
        "Cơm gà chiên": 35000,
        "Cơm thịt kho": 32000,
        "Cơm cá kho": 33000,
        "Cơm trứng chiên": 25000
    },
    "Món ăn thêm": {
        "Trứng ốp la": 10000,
        "Rau luộc": 12000,
        "Canh rau": 10000,
        "Đậu phụ sốt": 12000
    },
    "Đồ uống": {
        "Nước lọc": 5000,
        "Trà đá": 5000,
        "Nước ngọt": 12000,
        "Trà chanh": 15000
    }
}

PHU_THU_MANG_VE = 3000
HINH_THUC_PHUC_VU = ["Ăn tại quán", "Mang về"]
PHUONG_THUC_THANH_TOAN = ["Tiền mặt", "Chuyển khoản"]


def dinh_dang_tien(so_tien):
    return f"{so_tien:,.0f} đ"
