import tkinter as tk
from tkinter import ttk
import calendar

#from tkinter import* 

#Tao doi tuong cua so
pthon = tk.Tk()

#Thuoc tinh
pthon.title('QUAN LY QUAN CAFE')
#pthon.geometry('600x400+50+50')

window_width = 400
window_height = 600
 
# lấy kích thước màn hình
screen_width = pthon.winfo_screenwidth()
screen_height = pthon.winfo_screenheight()
 
# tính toán tọa độ để căn giữa
center_x = int(screen_width/2 - window_width / 2)
center_y = int(screen_height/2 - window_height / 2)
 
# đặt vị trí của cửa sổ ở trung tâm màn hình
pthon.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')

#Hien thi mot label
label =pthon.Label(pthon, 
                   text='QUAN LY QUAN CAFE',
                   font=("Helvetica", 14)
)
label.pack(ipadx=10, ipady=10)
 
pthon.mainloop()

