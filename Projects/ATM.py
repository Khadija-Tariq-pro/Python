import tkinter as tk
from tkinter import messagebox

# starting balance
balance = 1000

# functions
def check_balance():
    messagebox.showinfo("Balance", f"Your balance is: {balance}")

def deposit():
    global balance
    try:
        amount = float(entry.get())
        if amount <= 0:
            messagebox.showwarning("Invalid", "Enter a positive amount!")
        else:
            balance += amount
            messagebox.showinfo("Deposit", f"Deposited {amount}. New balance: {balance}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")
    entry.delete(0, tk.END)

def withdraw():
    global balance
    try:
        amount = float(entry.get())
        if amount <= 0:
            messagebox.showwarning("Invalid", "Enter a positive amount!")
        elif amount > balance:
            messagebox.showwarning("Withdraw", "Insufficient balance!")
        else:
            balance -= amount
            messagebox.showinfo("Withdraw", f"Withdrew {amount}. New balance: {balance}")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")
    entry.delete(0, tk.END)

def exit_atm():
    root.destroy()

# GUI window setup
root = tk.Tk()
root.title("ATM Machine")
root.geometry("300x300")
root.configure(bg="#2C3E50")

# Label
label = tk.Label(root, text="Enter Amount:", font=("Arial", 12), bg="#2C3E50", fg="white")
label.pack(pady=10)

# Entry field
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

# Buttons
btn_style = {"font": ("Arial", 12), "width": 15, "pady": 5}

tk.Button(root, text="Check Balance", command=check_balance, **btn_style).pack(pady=5)
tk.Button(root, text="Deposit", command=deposit, **btn_style).pack(pady=5)
tk.Button(root, text="Withdraw", command=withdraw, **btn_style).pack(pady=5)
tk.Button(root, text="Exit", command=exit_atm, **btn_style).pack(pady=5)

# run the app
root.mainloop()



