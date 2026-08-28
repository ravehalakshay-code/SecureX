import tkinter as tk
from tkinter import messagebox
import random
import string
import json
import os
import pyperclip
from cryptography.fernet import Fernet

# ---------- Encryption Setup ----------
def generate_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as f:
        f.write(key)

def load_key():
    return open("key.key", "rb").read()

if not os.path.exists("key.key"):
    generate_key()

fernet = Fernet(load_key())

# ---------- Password Generator ----------
def generate_password():
    try:
        length = int(length_entry.get() or 12)
    except:
        messagebox.showerror("Error", "Enter valid length")
        return

    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))

    password_var.set(password)
    pyperclip.copy(password)

# ---------- Save Encrypted ----------
def save_password():
    website = website_entry.get()
    user = user_entry.get()
    password = password_var.get()

    if not website or not user or not password:
        messagebox.showerror("Error", "Fill all fields")
        return

    data = {"website": website, "user": user, "password": password}

    file = "passwords.enc"

    if os.path.exists(file):
        with open(file, "rb") as f:
            decrypted = json.loads(fernet.decrypt(f.read()).decode())
    else:
        decrypted = []

    decrypted.append(data)

    encrypted = fernet.encrypt(json.dumps(decrypted).encode())

    with open(file, "wb") as f:
        f.write(encrypted)

    messagebox.showinfo("Saved", "Password stored securely!")

    website_entry.delete(0, tk.END)
    user_entry.delete(0, tk.END)
    password_var.set("")

def view_passwords():
    file = "passwords.enc"

    if not os.path.exists(file):
        messagebox.showinfo("Info", "No passwords saved yet.")
        return

    try:
        with open(file, "rb") as f:
            data = json.loads(fernet.decrypt(f.read()).decode())
    except Exception as e:
        messagebox.showerror("Error", f"Could not read passwords:\n{e}")
        return

    view_window = tk.Toplevel(root)
    view_window.title("Saved Passwords")
    view_window.geometry("500x350")

    text = tk.Text(view_window, wrap="word")
    text.pack(fill="both", expand=True, padx=10, pady=10)

    for item in data:
        text.insert(
            tk.END,
            f"Website : {item['website']}\n"
            f"User    : {item['user']}\n"
            f"Password: {item['password']}\n"
            f"{'-'*40}\n"
        )

    text.config(state="disabled")
# ---------- UI ----------
root = tk.Tk()
root.title("Password Manager")
root.geometry("350x350")
root.resizable(False, False)

tk.Label(root, text="Password Manager", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Website/App").pack()
website_entry = tk.Entry(root, width=30)
website_entry.pack()

tk.Label(root, text="Email/User ID").pack()
user_entry = tk.Entry(root, width=30)
user_entry.pack()

tk.Label(root, text="Password Length").pack()
length_entry = tk.Entry(root, width=10)
length_entry.pack(pady=5)

password_var = tk.StringVar() 

tk.Button(root, text="Generate Password", command=generate_password).pack(pady=5)

tk.Entry(root, textvariable=password_var, width=30, justify="center").pack()

tk.Button(root, text="Save Password", command=save_password).pack(pady=10)

tk.Button(
    root,
    text="View Passwords",
    command=view_passwords
).pack(pady=5)

root.mainloop()