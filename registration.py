import tkinter as tk
from tkinter import messagebox as ms
import sqlite3
from PIL import Image, ImageTk
import re
import sys
from subprocess import call

window = tk.Tk()
window.title("Register")
window.geometry("600x800")

# VARIABLES
Fullname = tk.StringVar()
address = tk.StringVar()
username = tk.StringVar()
Email = tk.StringVar()
Phoneno = tk.StringVar()
gender = tk.StringVar()
age = tk.StringVar()
password = tk.StringVar()
password1 = tk.StringVar()

# DB
conn = sqlite3.connect('evaluation.db')
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS registration(
    Fullname TEXT,address TEXT,username TEXT,
    Email TEXT UNIQUE,Phoneno TEXT,Gender TEXT,age TEXT,password TEXT)""")
conn.commit()

# SIMPLIFIED PASSWORD CHECK ✅
def password_check(p):
    return len(p) >= 4   # keep simple for project

def insert():
    fname = Fullname.get()
    addr = address.get()
    user = username.get()
    email = Email.get()
    mobile = Phoneno.get()
    gen = gender.get()
    ag = age.get()
    pwd = password.get()
    cnpwd = password1.get()

    regex = r'^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'

    if fname == "":
        ms.showerror("Error","Enter name")
    elif addr == "":
        ms.showerror("Error","Enter address")
    elif not re.match(regex,email):
        ms.showerror("Error","Invalid email")
    elif not mobile.isdigit() or len(mobile)!=10:
        ms.showerror("Error","Invalid phone")
    elif gen == "":
        ms.showerror("Error","Select gender")
    elif not ag.isdigit():
        ms.showerror("Error","Invalid age")
    elif not password_check(pwd):
        ms.showerror("Error","Password must be at least 4 characters")
    elif pwd != cnpwd:
        ms.showerror("Error","Passwords mismatch")
    else:
        try:
            cursor.execute("INSERT INTO registration VALUES (?,?,?,?,?,?,?,?)",
                           (fname,addr,user,email,mobile,gen,ag,pwd))
            conn.commit()
            ms.showinfo("Success","Registered successfully")
            window.destroy()
            call([sys.executable,"login.py"])
        except sqlite3.IntegrityError:
            ms.showerror("Error","Email already exists")

# BACKGROUND
img = Image.open("register.jpg").resize((600,800), Image.LANCZOS)
bg = ImageTk.PhotoImage(img)

bg_label = tk.Label(window, image=bg)
bg_label.place(x=0, y=0)
bg_label.lower()

# UI STYLE (no white boxes)
bg_color = "#f5e6d3"

def label(text, y):
    tk.Label(window, text=text, bg=bg_color).place(x=100, y=y)

def entry(var, y, show=None):
    tk.Entry(window, textvariable=var).place(x=300, y=y)

tk.Label(window, text="REGISTER", font=("Arial",20,"bold"),
         bg=bg_color).place(x=200, y=50)

label("Full Name",150); entry(Fullname,150)
label("Address",200); entry(address,200)
label("Email",250); entry(Email,250)
label("Phone",300); entry(Phoneno,300)

label("Gender",350)
tk.Radiobutton(window,text="Male",variable=gender,value="Male",bg=bg_color).place(x=300,y=350)
tk.Radiobutton(window,text="Female",variable=gender,value="Female",bg=bg_color).place(x=400,y=350)

label("Age",400); entry(age,400)
label("Username",450); entry(username,450)
label("Password",500); entry(password,500,"*")
label("Confirm",550); entry(password1,550,"*")

tk.Button(window,text="Register",command=insert,
          bg="red",fg="white").place(x=250,y=650)

window.mainloop()