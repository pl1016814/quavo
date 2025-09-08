import tkinter as tk
import sqlite3

userinfo = sqlite3.connect("userinfo.db")
cursor = userinfo.cursor()

root = tk.Tk()
root.title("Login")
root.geometry("960x540")

e1 = tk.StringVar()
e2 = tk.StringVar()
e3 = tk.StringVar()

def checkSQL():
    if cursor.execute(IF OBJECT_ID({e1.get()}, 'U') IS NOT NULL)

useridLabel = tk.Label(root, text="User ID:").grid(row=0, column=0)
useridEntry = tk.Entry(root, textvariable=e1).grid(row=0, column=1)
usernameLabel = tk.Label(root, text="Username:").grid(row=1, column=0)
usernameEntry = tk.Entry(root, textvariable=e2).grid(row=1, column=1)
passwordLabel = tk.Label(root, text="Password:").grid(row=2, column=0)
passwordEntry = tk.Entry(root, textvariable=e3).grid(row=2, column=1)
loginButton = tk.Button(root, text="Login", command=root.destroy).grid(row=3, column=0)

root.mainloop()