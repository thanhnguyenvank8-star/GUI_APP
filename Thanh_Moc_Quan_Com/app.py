import tkinter as tk
from trang_nhap import tao_trang_nhap
from trang_menu import tao_trang_menu


class UngDungQuanCom:
    def __init__(self, root):
        self.root = root
        self.root.title("Thành Mốc - Quản lý quán cơm")
        self.root.geometry("1000x680")
        self.root.minsize(850, 580)
        self.root.configure(bg="#eeeeee")

        self.khung_chinh = tk.Frame(root, bg="#eeeeee")
        self.khung_chinh.pack(fill="both", expand=True)

        self.trang_menu, self.cap_nhat_khach = tao_trang_menu(
            self.khung_chinh, self.quay_lai_trang_nhap, self.tao_don_moi
        )
        self.trang_nhap, self.entry_ten, self.entry_ban = tao_trang_nhap(
            self.khung_chinh, self.vao_thuc_don
        )
        self.hien_trang(self.trang_nhap)

    def hien_trang(self, trang):
        self.trang_nhap.pack_forget()
        self.trang_menu.pack_forget()
        trang.pack(fill="both", expand=True)

    def vao_thuc_don(self, ten, ban):
        self.cap_nhat_khach(ten, ban)
        self.hien_trang(self.trang_menu)

    def quay_lai_trang_nhap(self):
        self.hien_trang(self.trang_nhap)

    def tao_don_moi(self):
        self.entry_ten.delete(0, tk.END)
        self.entry_ban.delete(0, tk.END)
        self.hien_trang(self.trang_nhap)
        self.entry_ten.focus_set()


if __name__ == "__main__":
    cua_so = tk.Tk()
    ung_dung = UngDungQuanCom(cua_so)
    cua_so.mainloop()
