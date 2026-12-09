import tkinter as tk
from tkinter import messagebox


NEN = "#eeeeee"
TRANG = "#ffffff"
DEN = "#111111"
XAM = "#666666"


def tao_trang_nhap(parent, ham_chuyen_trang):
    frame = tk.Frame(parent, bg=NEN)

    khung = tk.Frame(
        frame, bg=TRANG, padx=40, pady=32,
        highlightthickness=1, highlightbackground="#cccccc"
    )
    khung.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(
        khung, text="THÀNH MỐC",
        font=("Arial", 26, "bold"), fg=DEN, bg=TRANG
    ).pack()

    tk.Label(
        khung, text="QUÁN CƠM GIA ĐÌNH",
        font=("Arial", 10, "bold"), fg=XAM, bg=TRANG
    ).pack(pady=(4, 22))

    tk.Label(
        khung, text="THÔNG TIN KHÁCH HÀNG",
        font=("Arial", 14, "bold"), fg=DEN, bg=TRANG
    ).pack(pady=(0, 18))

    tk.Label(
        khung, text="Tên khách hàng",
        font=("Arial", 10, "bold"), fg=DEN, bg=TRANG
    ).pack(anchor="w")

    entry_ten = tk.Entry(khung, font=("Arial", 12), width=32, relief="solid", bd=1)
    entry_ten.pack(ipady=7, pady=(5, 14))

    tk.Label(
        khung, text="Số bàn",
        font=("Arial", 10, "bold"), fg=DEN, bg=TRANG
    ).pack(anchor="w")

    entry_ban = tk.Entry(khung, font=("Arial", 12), width=32, relief="solid", bd=1)
    entry_ban.pack(ipady=7, pady=(5, 8))

    tk.Label(
        khung, text="Nếu mang về, nhập số 0 ở ô số bàn.",
        font=("Arial", 9), fg=XAM, bg=TRANG
    ).pack(anchor="w", pady=(0, 18))

    def xac_nhan():
        ten = entry_ten.get().strip()
        ban = entry_ban.get().strip()

        if not ten:
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập tên khách hàng.")
            entry_ten.focus_set()
            return

        if not ban.isdigit():
            messagebox.showwarning("Số bàn không hợp lệ", "Số bàn phải là số nguyên không âm.")
            entry_ban.focus_set()
            return

        ham_chuyen_trang(ten, ban)

    tk.Button(
        khung, text="VÀO THỰC ĐƠN", command=xac_nhan,
        font=("Arial", 10, "bold"), bg="#333333", fg="white",
        activebackground="#555555", activeforeground="white",
        relief="flat", padx=20, pady=10, cursor="hand2"
    ).pack(fill="x")

    return frame, entry_ten, entry_ban
