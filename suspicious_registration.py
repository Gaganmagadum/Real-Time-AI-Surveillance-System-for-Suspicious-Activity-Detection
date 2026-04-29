import tkinter as tk
from tkinter import messagebox as ms
import sqlite3
from PIL import Image, ImageTk
import re
import sys
from subprocess import call

window = tk.Tk()
window.geometry("600x800")
window.title("REGISTRATION FORM")

# ================= VARIABLES =================
Fullname = tk.StringVar()
address = tk.StringVar()
username = tk.StringVar()
Email = tk.StringVar()
Phoneno = tk.StringVar()
gender = tk.StringVar()
age = tk.StringVar()
password = tk.StringVar()
password1 = tk.StringVar()

# ================= DATABASE =================
conn = sqlite3.connect('evaluation.db')
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS registration(
    Fullname TEXT, address TEXT, username TEXT,
    Email TEXT, Phoneno TEXT, Gender TEXT,
    age TEXT, password TEXT)""")

conn.commit()

# ================= PASSWORD CHECK =================
def password_check(p):
    if len(p) < 6:
        return False
    if not any(i.isdigit() for i in p):
        return False
    if not any(i.isupper() for i in p):
        return False
    if not any(i.islower() for i in p):
        return False
    if not any(i in "$@#%" for i in p):
        return False
    return True

# ================= REGISTER FUNCTION =================
def insert():
    fname = Fullname.get().strip()
    addr = address.get().strip()
    user = username.get().strip()
    email = Email.get().strip()
    mobile = Phoneno.get().strip()
    gen = gender.get()
    ag = age.get().strip()
    pwd = password.get()
    cnpwd = password1.get()

    # Email validation
    regex = r'^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w{2,3}$'

    if fname == "" or fname.isdigit():
        ms.showerror("Error", "Enter valid name")
    elif addr == "":
        ms.showerror("Error", "Enter address")
    elif not re.match(regex, email):
        ms.showerror("Error", "Invalid email")
    elif not mobile.isdigit() or len(mobile) != 10:
        ms.showerror("Error", "Enter valid 10-digit phone")
    elif gen == "":
        ms.showerror("Error", "Select gender")
    elif not ag.isdigit() or int(ag) <= 0 or int(ag) > 100:
        ms.showerror("Error", "Enter valid age")
    elif pwd == "":
        ms.showerror("Error", "Enter password")
    elif not password_check(pwd):
        ms.showerror("Error", "Weak password")
    elif pwd != cnpwd:
        ms.showerror("Error", "Passwords do not match")
    else:
        cursor.execute("SELECT * FROM registration WHERE username=?", (user,))
        if cursor.fetchone():
            ms.showerror("Error", "Username already exists")
            return

        cursor.execute("""INSERT INTO registration
        (Fullname, address, username, Email, Phoneno, Gender, age, password)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (fname, addr, user, email, mobile, gen, ag, pwd))

        conn.commit()
        ms.showinfo("Success", "Account created")

        window.destroy()
        call([sys.executable, "login.py"])

# ================= BACKGROUND =================
img = Image.open("register.jpg").resize((600, 800), Image.LANCZOS)
bg = ImageTk.PhotoImage(img)
tk.Label(window, image=bg).place(x=0, y=0)

# ================= UI =================
tk.Label(window, text="REGISTRATION FORM",
         font=("Times", 25, "bold"),
         bg="#FFF5EE", fg="#800517").place(x=150, y=40)

def add_label(text, y):
    tk.Label(window, text=text, bg="white",
             font=("Times", 12, "bold")).place(x=100, y=y)

def add_entry(var, y, show=None):
    tk.Entry(window, textvariable=var, show=show).place(x=300, y=y)

add_label("Full Name",150); add_entry(Fullname,150)
add_label("Address",200); add_entry(address,200)
add_label("Email",250); add_entry(Email,250)
add_label("Phone",300); add_entry(Phoneno,300)

add_label("Gender",350)
tk.Radiobutton(window,text="Male",variable=gender,value="Male").place(x=300,y=350)
tk.Radiobutton(window,text="Female",variable=gender,value="Female").place(x=400,y=350)

add_label("Age",400); add_entry(age,400)
add_label("Username",450); add_entry(username,450)
add_label("Password",500); add_entry(password,500,"*")
add_label("Confirm Password",550); add_entry(password1,550,"*")

tk.Button(window, text="Register",
          bg="red", fg="white",
          command=insert).place(x=250, y=650)

window.mainloop()