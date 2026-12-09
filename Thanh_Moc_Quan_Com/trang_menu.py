import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from data import (
    THUC_DON, PHU_THU_MANG_VE, PHUONG_THUC_THANH_TOAN,
    HINH_THUC_PHUC_VU, dinh_dang_tien
)


NEN = "#eeeeee"
TRANG = "#ffffff"
DEN = "#111111"


def tao_trang_menu(parent, ham_quay_lai, ham_tao_don_moi):
    trang = tk.Frame(parent, bg=NEN, padx=15, pady=12)
    khach = {"ten": "", "ban": ""}
    gio_hang = []

    # Tieu de va thanh cong cu
    header = tk.Frame(trang, bg=TRANG, padx=15, pady=12)
    header.pack(fill="x", pady=(0, 9))
    tk.Label(header, text="THÀNH MỐC", font=("Arial", 20, "bold"),
             bg=TRANG, fg=DEN).pack(side="left")
    tk.Label(header, text="QUÁN CƠM GIA ĐÌNH", font=("Arial", 10),
             bg=TRANG, fg="#666666").pack(side="left", padx=15)

    thanh_cong_cu = tk.Frame(trang, bg=NEN)
    thanh_cong_cu.pack(fill="x", pady=(0, 9))
    btn_quay_lai = tk.Button(thanh_cong_cu, text="← Quay lại", command=ham_quay_lai)
    btn_quay_lai.pack(side="left")
    lbl_khach = tk.Label(thanh_cong_cu, bg=NEN, fg=DEN, font=("Arial", 10, "bold"))
    lbl_khach.pack(side="left", padx=12)
    btn_moi = tk.Button(thanh_cong_cu, text="Đơn mới", command=ham_tao_don_moi)
    btn_moi.pack(side="right")

    # Chia giao dien thanh hai cot
    noi_dung = tk.Frame(trang, bg=NEN)
    noi_dung.pack(fill="both", expand=True)
    trai = tk.Frame(noi_dung, bg=TRANG, padx=14, pady=14)
    trai.pack(side="left", fill="both", expand=True, padx=(0, 9))
    phai = tk.Frame(noi_dung, bg=TRANG, width=365, padx=14, pady=14)
    phai.pack(side="right", fill="y")
    phai.pack_propagate(False)

    # Khu vuc chon mon
    tk.Label(trai, text="THỰC ĐƠN", font=("Arial", 14, "bold"),
             bg=TRANG, fg=DEN).pack(anchor="w", pady=(0, 12))

    chon = tk.Frame(trai, bg=TRANG)
    chon.pack(fill="x")
    danh_muc_var = tk.StringVar(value=list(THUC_DON.keys())[0])
    mon_var = tk.StringVar()
    so_luong_var = tk.StringVar(value="1")
    ghi_chu = tk.StringVar()

    tk.Label(chon, text="Danh mục", bg=TRANG).grid(row=0, column=0, sticky="w", padx=3, pady=4)
    cb_danh_muc = ttk.Combobox(
        chon, textvariable=danh_muc_var, values=list(THUC_DON.keys()),
        state="readonly", width=17
    )
    cb_danh_muc.grid(row=1, column=0, padx=3, sticky="w")

    tk.Label(chon, text="Món ăn", bg=TRANG).grid(row=0, column=1, sticky="w", padx=3, pady=4)
    cb_mon = ttk.Combobox(chon, textvariable=mon_var, state="readonly", width=22)
    cb_mon.grid(row=1, column=1, padx=3, sticky="w")

    tk.Label(chon, text="Số lượng", bg=TRANG).grid(row=0, column=2, sticky="w", padx=3, pady=4)
    spn = tk.Spinbox(chon, from_=1, to=50, textvariable=so_luong_var, width=5)
    spn.grid(row=1, column=2, padx=3)

    gia_label = tk.Label(trai, text="Giá: --", bg=TRANG, fg=DEN,
                         font=("Arial", 11, "bold"))
    gia_label.pack(anchor="w", pady=12)

    def cap_nhat_gia(*_):
        gia = THUC_DON.get(danh_muc_var.get(), {}).get(mon_var.get())
        gia_label.config(
            text=f"Giá: {dinh_dang_tien(gia)}" if gia is not None else "Giá: --"
        )

    def cap_nhat_mon(*_):
        ds_mon = list(THUC_DON[danh_muc_var.get()].keys())
        cb_mon["values"] = ds_mon
        mon_var.set(ds_mon[0] if ds_mon else "")
        cap_nhat_gia()

    cb_danh_muc.bind("<<ComboboxSelected>>", cap_nhat_mon)
    cb_mon.bind("<<ComboboxSelected>>", cap_nhat_gia)
    cap_nhat_mon()

    tk.Label(trai, text="Ghi chú món ăn", bg=TRANG).pack(anchor="w", pady=(8, 4))
    entry_ghi_chu = tk.Entry(trai, textvariable=ghi_chu, font=("Arial", 10))
    entry_ghi_chu.pack(fill="x", ipady=5)

    # Khu vuc gio hang
    tk.Label(phai, text="ĐƠN HÀNG", font=("Arial", 14, "bold"),
             bg=TRANG, fg=DEN).pack(anchor="w", pady=(0, 10))

    bang = ttk.Treeview(phai, columns=("mon", "sl", "tien"), show="headings", height=10)
    bang.heading("mon", text="Món")
    bang.heading("sl", text="SL")
    bang.heading("tien", text="Thành tiền")
    bang.column("mon", width=140)
    bang.column("sl", width=35, anchor="center")
    bang.column("tien", width=105, anchor="e")
    bang.pack(fill="both", expand=True, pady=5)

    phuc_vu = tk.StringVar(value=HINH_THUC_PHUC_VU[0])
    pt = tk.StringVar(value=PHUONG_THUC_THANH_TOAN[0])

    def tinh_tien():
        tam = sum(item["don_gia"] * item["so_luong"] for item in gio_hang)
        phu = PHU_THU_MANG_VE if phuc_vu.get() == "Mang về" and gio_hang else 0
        return tam, phu, tam + phu

    lbl_tam = tk.Label(phai, bg=TRANG, fg=DEN)
    lbl_tam.pack(anchor="e", pady=2)
    lbl_phu = tk.Label(phai, bg=TRANG, fg=DEN)
    lbl_phu.pack(anchor="e", pady=2)
    lbl_tong = tk.Label(phai, bg=TRANG, fg=DEN, font=("Arial", 14, "bold"))
    lbl_tong.pack(anchor="e", pady=7)

    def ve_gio_hang():
        for item in bang.get_children():
            bang.delete(item)
        for i, mon in enumerate(gio_hang):
            tien = mon["don_gia"] * mon["so_luong"]
            bang.insert("", "end", iid=str(i),
                        values=(mon["ten"], mon["so_luong"], dinh_dang_tien(tien)))
        tam, phu, tong = tinh_tien()
        lbl_tam.config(text=f"Tạm tính: {dinh_dang_tien(tam)}")
        lbl_phu.config(text=f"Phụ thu: {dinh_dang_tien(phu)}")
        lbl_tong.config(text=f"TỔNG CỘNG: {dinh_dang_tien(tong)}")

    def them_mon():
        try:
            sl = int(so_luong_var.get())
            if not 1 <= sl <= 50:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Lỗi", "Số lượng phải từ 1 đến 50.")
            return

        ten_mon = mon_var.get()
        if not ten_mon:
            return

        gio_hang.append({
            "ten": ten_mon,
            "so_luong": sl,
            "don_gia": THUC_DON[danh_muc_var.get()][ten_mon],
            "ghi_chu": ghi_chu.get().strip()
        })
        ghi_chu.set("")
        so_luong_var.set("1")
        ve_gio_hang()

    btn_them = tk.Button(
        trai, text="+ THÊM VÀO ĐƠN", command=them_mon,
        font=("Arial", 10, "bold"), bg="#333333", fg="white",
        activebackground="#555555", activeforeground="white",
        relief="flat", padx=14, pady=8
    )
    btn_them.pack(anchor="w", pady=12)

    def xoa_mon():
        if bang.selection():
            gio_hang.pop(int(bang.selection()[0]))
            ve_gio_hang()

    def giam_mon():
        if not bang.selection():
            return
        vi_tri = int(bang.selection()[0])
        if gio_hang[vi_tri]["so_luong"] > 1:
            gio_hang[vi_tri]["so_luong"] -= 1
        else:
            gio_hang.pop(vi_tri)
        ve_gio_hang()

    nut_hang = tk.Frame(phai, bg=TRANG)
    nut_hang.pack(fill="x", pady=5)
    btn_giam = tk.Button(nut_hang, text="− Giảm 1", command=giam_mon, padx=10)
    btn_giam.pack(side="left")
    btn_xoa = tk.Button(nut_hang, text="Xóa món", command=xoa_mon, padx=10)
    btn_xoa.pack(side="right")

    # Hinh thuc phuc vu va thanh toan
    tk.Label(phai, text="Hình thức phục vụ", bg=TRANG).pack(anchor="w", pady=(9, 4))
    cb_phuc_vu = ttk.Combobox(
        phai, textvariable=phuc_vu, values=HINH_THUC_PHUC_VU, state="readonly"
    )
    cb_phuc_vu.pack(fill="x", pady=3)

    tk.Label(phai, text="Thanh toán", bg=TRANG).pack(anchor="w", pady=(7, 4))
    cb_pt = ttk.Combobox(
        phai, textvariable=pt, values=PHUONG_THUC_THANH_TOAN, state="readonly"
    )
    cb_pt.pack(fill="x", pady=3)
    cb_phuc_vu.bind("<<ComboboxSelected>>", lambda event: ve_gio_hang())

    def khoa_don():
        # Sau khi thanh toan, chi khoa cac thao tac cua don hien tai.
        # Hai nut Quay lai va Don moi van duoc phep su dung.
        cac_nut = [
            cb_phuc_vu, cb_pt, cb_danh_muc, cb_mon,
            spn, entry_ghi_chu, btn_them,
            btn_thanh_toan, btn_giam, btn_xoa
        ]
        for widget in cac_nut:
            widget.configure(state="disabled")

    def thanh_toan():
        if not gio_hang:
            messagebox.showwarning("Lỗi", "Đơn hàng đang trống.")
            return

        tam, phu, tong = tinh_tien()
        if not messagebox.askyesno(
            "Xác nhận thanh toán",
            f"Tổng tiền: {dinh_dang_tien(tong)}\nBạn xác nhận thanh toán?"
        ):
            return

        thoi_gian = datetime.now()
        ten_file = f"hoa_don_ban_{khach['ban']}.txt"
        noi_dung = [
            "QUAN COM THANH MOC",
            f"Thoi gian: {thoi_gian:%d/%m/%Y %H:%M:%S}",
            f"Khach hang: {khach['ten']}",
            f"Ban: {khach['ban']}",
            f"Phuc vu: {phuc_vu.get()}",
            f"Thanh toan: {pt.get()}",
            "CHI TIET DON HANG:"
        ]

        for i, mon in enumerate(gio_hang, 1):
            tien = mon["don_gia"] * mon["so_luong"]
            noi_dung.append(
                f"{i}. {mon['ten']} x{mon['so_luong']} - {dinh_dang_tien(tien)}"
            )
            if mon["ghi_chu"]:
                noi_dung.append(f"Ghi chu: {mon['ghi_chu']}")

        noi_dung.extend([
            f"Tam tinh: {dinh_dang_tien(tam)}",
            f"Phu thu: {dinh_dang_tien(phu)}",
            f"TONG CONG: {dinh_dang_tien(tong)}"
        ])

        try:
            with open(ten_file, "a", encoding="utf-8") as file:
                file.write("\n" + "=" * 40 + "\n")
                file.write("\n".join(noi_dung) + "\n")
        except OSError as loi:
            messagebox.showerror("Không thể lưu hóa đơn", str(loi))
            return

        messagebox.showinfo("Thành công", f"Đã lưu hóa đơn vào {ten_file}")
        # Xóa giỏ hàng để có thể tiếp tục tạo và thanh toán đơn tiếp theo.
        gio_hang.clear()
        ghi_chu.set("")
        so_luong_var.set("1")
        ve_gio_hang()

    btn_thanh_toan = tk.Button(
        phai, text="THANH TOÁN VÀ XUẤT HÓA ĐƠN",
        command=thanh_toan, font=("Arial", 10, "bold"),
        bg="#333333", fg="white", activebackground="#555555",
        activeforeground="white", relief="flat", pady=9
    )
    btn_thanh_toan.pack(fill="x", pady=(10, 0))

    def cap_nhat_khach(ten, ban):
        khach.update({"ten": ten, "ban": ban})
        lbl_khach.config(text=f"Khách hàng: {ten} | Bàn: {ban}")
        gio_hang.clear()

        cac_nut = [
            btn_quay_lai, btn_moi, cb_phuc_vu, cb_pt,
            cb_danh_muc, cb_mon, spn, entry_ghi_chu,
            btn_them, btn_thanh_toan, btn_giam, btn_xoa
        ]
        for widget in cac_nut:
            if isinstance(widget, ttk.Combobox):
                widget.configure(state="readonly")
            else:
                widget.configure(state="normal")
        ve_gio_hang()

    return trang, cap_nhat_khach

