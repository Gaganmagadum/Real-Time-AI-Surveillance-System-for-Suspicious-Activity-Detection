import tkinter as tk
from PIL import Image, ImageTk
import sys
from subprocess import call

root = tk.Tk()
root.state('zoomed')
root.title("Dashboard")

img = Image.open("new5.jpg").resize((1530,900), Image.LANCZOS)
bg = ImageTk.PhotoImage(img)
tk.Label(root,image=bg).place(x=0,y=0)

tk.Label(root,text="Suspicious Activity Detection",
         font=("Times",35,"bold"),
         bg="black",fg="magenta").pack()

def open_login():
    call([sys.executable,"login.py"])

def open_register():
    call([sys.executable,"registration.py"])

tk.Button(root,text="LOGIN",command=open_login,width=20).place(x=50,y=200)
tk.Button(root,text="REGISTER",command=open_register,width=20).place(x=50,y=300)

root.mainloop()