import tkinter as tk
from tkinter import messagebox


# Login function
def login():

    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if not username and not password:
        messagebox.showerror(
            "Error",
            "Please Enter Username and Password."
        )

    elif not username:
        messagebox.showerror(
            "Error",
            "Username cannot be empty."
        )

    elif not password:
        messagebox.showerror(
            "Error",
            "Password cannot be empty."
        )

    else:
        messagebox.showinfo(
            "Success",
            "Login Information Submitted successfully!"
        )

# Create main window
root = tk.Tk()

root.title("Login System")
root.geometry("400x300")
root.resizable(False, False)


# Username field
tk.Label(root, text="Username:").pack(pady=10)

username_entry = tk.Entry(root, width=30)
username_entry.pack(pady=10)


# Password field
tk.Label(root, text="Password:").pack(pady=5)

password_entry = tk.Entry(root, width=30, show="*")
password_entry.pack(pady=5)


# Login button
login_button = tk.Button(
    root,
    text="Login",
    command=login
)

login_button.pack(pady=20)


# Start application
root.mainloop()