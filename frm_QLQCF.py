import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry

#======== Ham canh giua cua so ========
def center_window(win, w=700, h=500):
 ws = win.winfo_screenwidth()   
 hs = win.winfo_screenheight()
 x = (ws // 2) - (w // 2)
 y = (hs // 2) - (h // 2)
 win.geometry(f'{w}x{h}+{x}+{y}')

 #======== Cua so chinh ========
 pthon = tk.TK()
 pthon.title("QUAN LY QUAN CAFE")
 center_window(pthon, 700, 500)
 pthon.resizable(False, False)

 #======== Tieu de ========
 lbl_title = tk.Label(pthon, text=" QUAN LY QUAN CAFE", font=("Arial", 18, "bold"))
 lbl_title.pack(pady=10)

 #======== Frame nhap thong tin ========
 frame_info = tk.Frame(pthon)
 frame_info.pack(pady=5, padx=10, fill="x")

 tk.Label(frame_info, next="Ma so").grid(row=0, column=0, padx=5, pady=5,sticky="w")
 entry_maso = tk.Entry(frame_info, width=10)
 entry_maso.gird(row=0, column=1, padx=5, pady=5, sticky="w")

 pthon.mainloop()