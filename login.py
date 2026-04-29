import tkinter as tk
from tkinter import messagebox as ms
import sqlite3
from PIL import Image, ImageTk
import sys
from subprocess import call

root = tk.Tk()
root.title("Login")
root.state('zoomed')

email_var = tk.StringVar()
password = tk.StringVar()

# BACKGROUND
img = Image.open("1.jpg").resize((1530,900), Image.LANCZOS)
bg = ImageTk.PhotoImage(img)

bg_label = tk.Label(root, image=bg)
bg_label.place(x=0,y=0)
bg_label.lower()

def login():
    email = email_var.get()
    pwd = password.get()

    with sqlite3.connect('evaluation.db') as db:
        cursor = db.cursor()

        cursor.execute("SELECT * FROM registration WHERE Email=? AND password=?",
                       (email,pwd))

        if cursor.fetchone():
            ms.showinfo("Success","Login successful")
            root.destroy()
            call([sys.executable,"suspicious_login.py"])
        else:
            ms.showerror("Error","Invalid login")

def register():
    root.destroy()
    call([sys.executable,"registration.py"])

# FRAME
frame = tk.Frame(root, bg="#8B1C62")
frame.place(relx=0.5, rely=0.5, anchor="center")
frame.lift()

tk.Label(frame,text="Login",bg="#8B1C62",fg="white",
         font=("Arial",20,"bold")).grid(row=0,columnspan=2)

tk.Label(frame,text="Email",bg="#8B1C62",fg="white").grid(row=1,column=0)
tk.Entry(frame,textvariable=email_var).grid(row=1,column=1)

tk.Label(frame,text="Password",bg="#8B1C62",fg="white").grid(row=2,column=0)
tk.Entry(frame,textvariable=password,show="*").grid(row=2,column=1)

tk.Button(frame,text="Login",command=login,bg="green").grid(row=3,column=1)
tk.Button(frame,text="Register",command=register,bg="red").grid(row=3,column=0)

root.mainloop()