import tkinter as tk
from tkinter import messagebox

# initialize list
task = []

# ---- Functions ----
def add_task():
    task_name = task_entry.get()
    if task_name:
        task.append(task_name)
        messagebox.showinfo("Task Added", f"Task '{task_name}' added successfully")
        task_entry.delete(0, tk.END)
        update_listbox()
    else:
        messagebox.showwarning("Warning", "Please enter a task")

def view_tasks():
    if task:
        tasks_str = "\n".join([f"{i+1}. {t}" for i, t in enumerate(task)])
        messagebox.showinfo("Your Tasks", tasks_str)
    else:
        messagebox.showinfo("Your Tasks", "The list is empty")

def remove_task():
    task_remove = task_entry.get()
    if task_remove in task:
        task.remove(task_remove)
        messagebox.showinfo("Task Removed", f"Task '{task_remove}' removed successfully")
        task_entry.delete(0, tk.END)
        update_listbox()
    else:
        messagebox.showwarning("Error", "Task not found or invalid input")

def exit_app():
    messagebox.showinfo("Exit", "Good bye! Your tasks are saved")
    root.destroy()

def update_listbox():
    task_listbox.delete(0, tk.END)
    for t in task:
        task_listbox.insert(tk.END, t)

# ---- UI Setup ----
root = tk.Tk()
root.title("To-Do List Manager")
root.geometry("400x400")

# Entry box
task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=10)

# Buttons
btn_add = tk.Button(root, text="1. Add Task", width=20, command=add_task)
btn_add.pack(pady=5)

btn_view = tk.Button(root, text="2. View Tasks", width=20, command=view_tasks)
btn_view.pack(pady=5)

btn_remove = tk.Button(root, text="3. Remove Task", width=20, command=remove_task)
btn_remove.pack(pady=5)

btn_exit = tk.Button(root, text="4. Exit", width=20, command=exit_app)
btn_exit.pack(pady=5)

# Listbox for showing tasks
task_listbox = tk.Listbox(root, width=40, height=10)
task_listbox.pack(pady=10)

root.mainloop()
