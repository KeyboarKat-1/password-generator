import random
import string
import tkinter as tk
from tkinter import messagebox
import hashlib
import requests

def check_pwned(password):

    sha1_password = hashlib.sha1(
        password.encode('utf-8')
    ).hexdigest().upper()

    first5 = sha1_password[:5]
    tail = sha1_password[5:]

    url = f"https://api.pwnedpasswords.com/range/{first5}"

    response = requests.get(url)

    hashes = (line.split(':') for line in response.text.splitlines())

    for h, count in hashes:
        if h == tail:
            return f"WARNING! Password found {count} times in data breaches."

    return "Safe Password"

# ---------------- PASSWORD GENERATOR ---------------- #

def generate_password():

    length = slider.get()

    characters = ""

    if upper_var.get():
        characters += string.ascii_uppercase

    if lower_var.get():
        characters += string.ascii_lowercase

    if digit_var.get():
        characters += string.digits

    if symbol_var.get():
        characters += string.punctuation

    if characters == "":
        messagebox.showerror("Error", "Please select at least one option")
        return

    password = ''.join(random.choice(characters) for _ in range(length)) 
    
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    check_strength(password)
    result = check_pwned(password)
    if "WARNING" in result:
        messagebox.showwarning("Security Warning", result)
    else:
        messagebox.showinfo("Security Check", result)


# ---------------- PASSWORD STRENGTH ---------------- #

def check_strength(password):

    strength = "Weak"

    if len(password) >= 8:
        strength = "Medium"

    if (
        len(password) >= 12 and
        any(c.isupper() for c in password) and
        any(c.isdigit() for c in password) and
        any(c in string.punctuation for c in password)
    ):
        strength = "Strong"

    strength_label.config(text=f"Strength: {strength}")


# ---------------- COPY PASSWORD ---------------- #

def copy_password():

    root.clipboard_clear()
    root.clipboard_append(password_entry.get())

    messagebox.showinfo("Copied", "Password copied successfully!")


# ---------------- SAVE PASSWORD ---------------- #

def save_password():

    password = password_entry.get()

    if password == "":
        messagebox.showerror("Error", "Generate password first")
        return

    with open("passwords.txt", "a") as file:
        file.write(password + "\n")

    messagebox.showinfo("Saved", "Password saved successfully!")


# ---------------- MAIN WINDOW ---------------- #

root = tk.Tk()

root.title("Password Generator")

root.geometry("500x500")

root.configure(bg="#2c3e50")


# ---------------- TITLE ---------------- #

title_label = tk.Label(
    root,
    text="Password Generator",
    font=("Arial", 20, "bold"),
    bg="#2c3e50",
    fg="white"
)

title_label.pack(pady=20)


# ---------------- PASSWORD BOX ---------------- #

password_entry = tk.Entry(
    root,
    font=("Arial", 16),
    width=30,
    justify="center"
)

password_entry.pack(pady=10)


# ---------------- SLIDER ---------------- #

slider_label = tk.Label(
    root,
    text="Select Password Length",
    font=("Arial", 12),
    bg="#2c3e50",
    fg="white"
)

slider_label.pack()

slider = tk.Scale(
    root,
    from_=4,
    to=30,
    orient="horizontal",
    length=300
)

slider.set(12)

slider.pack(pady=10)


# ---------------- CHECKBOXES ---------------- #

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digit_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

checkbox_frame = tk.Frame(root, bg="#2c3e50")

checkbox_frame.pack(pady=10)

tk.Checkbutton(
    checkbox_frame,
    text="Uppercase",
    variable=upper_var,
    bg="#2c3e50",
    fg="white"
).grid(row=0, column=0, padx=10)

tk.Checkbutton(
    checkbox_frame,
    text="Lowercase",
    variable=lower_var,
    bg="#2c3e50",
    fg="white"
).grid(row=0, column=1, padx=10)

tk.Checkbutton(
    checkbox_frame,
    text="Numbers",
    variable=digit_var,
    bg="#2c3e50",
    fg="white"
).grid(row=1, column=0, padx=10)

tk.Checkbutton(
    checkbox_frame,
    text="Symbols",
    variable=symbol_var,
    bg="#2c3e50",
    fg="white"
).grid(row=1, column=1, padx=10)


# ---------------- BUTTONS ---------------- #

generate_button = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    bg="#27ae60",
    fg="white",
    padx=10,
    pady=5,
    command=generate_password
)

generate_button.pack(pady=10)


copy_button = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="#2980b9",
    fg="white",
    padx=10,
    pady=5,
    command=copy_password
)

copy_button.pack(pady=10)


save_button = tk.Button(
    root,
    text="Save Password",
    font=("Arial", 12, "bold"),
    bg="#8e44ad",
    fg="white",
    padx=10,
    pady=5,
    command=save_password
)

save_button.pack(pady=10)


# ---------------- STRENGTH LABEL ---------------- #

strength_label = tk.Label(
    root,
    text="Strength: ",
    font=("Arial", 14, "bold"),
    bg="#2c3e50",
    fg="yellow"
)

strength_label.pack(pady=20)


# ---------------- RUN APP ---------------- #

root.mainloop()