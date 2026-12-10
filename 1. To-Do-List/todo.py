import tkinter as tk

root = tk.Tk()
root.title("Mahir Hoque's To-Do List")
root.geometry("400x500")

# StringVar for the task counter
count_var = tk.StringVar()
count_var.set("Tasks: 0")

def update_count():
    count_var.set(f"Tasks: {task_list.size()}")

def add_task():
    task = entry.get()
    if task != "":
        task_list.insert(tk.END, task)
        entry.delete(0, tk.END)
        update_count()

def delete_task():
    selected = task_list.curselection()
    if selected:
        task_list.delete(selected[0])
        update_count()

# Widgets
label = tk.Label(root, text="New task:", font=("Arial", 12))
label.pack(pady=10)

entry = tk.Entry(root, width=30, font=("Arial", 12))
entry.pack(pady=5)
entry.bind("<Return>", lambda event: add_task())

add_btn = tk.Button(root, text="Add Task", font=("Arial", 12),
                    command=add_task)
add_btn.pack(pady=5)

task_list = tk.Listbox(root, width=40, height=15, font=("Arial", 12))
task_list.pack(pady=10)

del_btn = tk.Button(root, text="Delete Selected", font=("Arial", 12),
                    command=delete_task)
del_btn.pack(pady=5)

count_label = tk.Label(root, textvariable=count_var, font=("Arial", 10))
count_label.pack()

root.mainloop()
