import tkinter as tk
from tkinter import ttk, messagebox
import json, os

# === FILE SETUP ===
STUDENTS_FILE = "students.json"
ADMINS_FILE = "admins.json"

if not os.path.exists(STUDENTS_FILE):
    with open(STUDENTS_FILE, "w") as f:
        json.dump({}, f)
if not os.path.exists(ADMINS_FILE):
    with open(ADMINS_FILE, "w") as f:
        json.dump({"admin": {"password": "admin123"}}, f)

# === LOGIN WINDOW ===
def login_window():
    window = tk.Tk()
    window.title("Student Login System")
    window.state('zoomed')  # Fullscreen effect

    # --- Theme colors ---
    bg_color = "#0f172a"
    fg_color = "#38bdf8"
    window.config(bg=bg_color)

    # --- Title ---
    title = tk.Label(window, text="🎓 Student Login System", 
                     bg=bg_color, fg=fg_color, font=("Poppins SemiBold", 32))
    title.pack(pady=50)

    frame = tk.Frame(window, bg="#1e293b", bd=3, relief="ridge")
    frame.place(relx=0.5, rely=0.5, anchor="center", width=450, height=400)

    tk.Label(frame, text="Username:", bg="#1e293b", fg="white", font=("Poppins", 14)).pack(pady=10)
    username_entry = tk.Entry(frame, font=("Poppins", 14), width=25)
    username_entry.pack(pady=5)

    tk.Label(frame, text="Password:", bg="#1e293b", fg="white", font=("Poppins", 14)).pack(pady=10)
    password_entry = tk.Entry(frame, show="*", font=("Poppins", 14), width=25)
    password_entry.pack(pady=5)

    # --- Show password toggle ---
    def toggle_password():
        if show_pass.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")

    show_pass = tk.BooleanVar()
    tk.Checkbutton(frame, text="Show Password", variable=show_pass, command=toggle_password,
                   bg="#1e293b", fg="white", font=("Poppins", 10),
                   activebackground="#1e293b", selectcolor="#1e293b").pack(pady=5)

    tk.Label(frame, text="Login as:", bg="#1e293b", fg="white", font=("Poppins", 14)).pack(pady=10)
    role_var = tk.StringVar(value="student")
    ttk.Combobox(frame, textvariable=role_var, values=["student", "admin"], state="readonly", width=18).pack(pady=5)

    def handle_login():
        username = username_entry.get().strip()
        password = password_entry.get().strip()
        role = role_var.get()

        if not username or not password:
            messagebox.showerror("Error", "Please fill all fields")
            return

        if role == "admin":
            with open(ADMINS_FILE, "r") as f:
                admins = json.load(f)
            if username in admins and admins[username]["password"] == password:
                messagebox.showinfo("Welcome", f"Welcome Admin {username}")
                window.destroy()
                admin_dashboard()
            else:
                messagebox.showerror("Error", "Invalid admin credentials")

        else:
            with open(STUDENTS_FILE, "r") as f:
                students = json.load(f)
            if username in students and students[username]["password"] == password:
                messagebox.showinfo("Welcome", f"Welcome Student {username}")
                window.destroy()
                student_panel(username)
            else:
                messagebox.showerror("Error", "Invalid student credentials")

    # --- Login Button ---
    login_btn = tk.Button(frame, text="Login", command=handle_login,
                          bg=fg_color, fg="black", font=("Poppins SemiBold", 14),
                          width=20, height=1, activebackground="white")
    login_btn.pack(pady=25)

    window.mainloop()

# === ADMIN DASHBOARD ===
def admin_dashboard():
    root = tk.Tk()
    root.title("Admin Panel")
    root.state("zoomed")
    root.config(bg="#0f172a")

    sidebar = tk.Frame(root, bg="#1e293b", width=220)
    sidebar.pack(side="left", fill="y")

    tk.Label(sidebar, text="🧠 Admin Panel", bg="#1e293b", fg="#38bdf8",
             font=("Poppins SemiBold", 18)).pack(pady=30)

    # --- Buttons ---
    tk.Button(sidebar, text="Refresh Table", font=("Poppins", 12),
              bg="#38bdf8", fg="black", width=18, command=lambda: refresh_table()).pack(pady=10)
    tk.Button(sidebar, text="Add Student", font=("Poppins", 12),
              bg="#38bdf8", fg="black", width=18, command=add_student).pack(pady=10)
    tk.Button(sidebar, text="Delete Student", font=("Poppins", 12),
              bg="#38bdf8", fg="black", width=18, command=delete_student).pack(pady=10)
    tk.Button(sidebar, text="Logout", font=("Poppins", 12),
              bg="red", fg="white", width=18, command=lambda: [root.destroy(), login_window()]).pack(pady=30)

    # --- Table View ---
    table_frame = tk.Frame(root, bg="#0f172a")
    table_frame.pack(side="right", fill="both", expand=True, padx=30, pady=30)

    global tree
    columns = ("Username", "Password", "Batch")
    tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=25)
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=250)
    tree.pack(fill="both", expand=True)

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", background="#1e293b", foreground="white", rowheight=30, fieldbackground="#1e293b")
    style.configure("Treeview.Heading", background="#38bdf8", foreground="black", font=("Poppins SemiBold", 13))

    refresh_table()
    root.mainloop()

def refresh_table():
    with open(STUDENTS_FILE, "r") as f:
        students = json.load(f)

    for item in tree.get_children():
        tree.delete(item)
    for uname, data in students.items():
        password = data.get("password", "N/A")
        batch = data.get("batch", "N/A")
        tree.insert("", "end", values=(uname, password, batch))

def add_student():
    win = tk.Toplevel()
    win.title("Add Student")
    win.geometry("400x350")
    win.config(bg="#0f172a")

    tk.Label(win, text="Username:", fg="white", bg="#0f172a", font=("Poppins", 12)).pack(pady=10)
    uname_entry = tk.Entry(win, font=("Poppins", 12))
    uname_entry.pack(pady=5)

    tk.Label(win, text="Password:", fg="white", bg="#0f172a", font=("Poppins", 12)).pack(pady=10)
    pwd_entry = tk.Entry(win, font=("Poppins", 12))
    pwd_entry.pack(pady=5)

    tk.Label(win, text="Batch:", fg="white", bg="#0f172a", font=("Poppins", 12)).pack(pady=10)
    batch_entry = tk.Entry(win, font=("Poppins", 12))
    batch_entry.pack(pady=5)

    def save():
        uname = uname_entry.get().strip()
        pwd = pwd_entry.get().strip()
        batch = batch_entry.get().strip()

        if not uname or not pwd:
            messagebox.showerror("Error", "Please fill all fields")
            return
        with open(STUDENTS_FILE, "r") as f:
            data = json.load(f)
        data[uname] = {"password": pwd, "batch": batch}
        with open(STUDENTS_FILE, "w") as f:
            json.dump(data, f, indent=4)
        messagebox.showinfo("Success", "Student added successfully")
        refresh_table()
        win.destroy()

    tk.Button(win, text="Save", bg="#38bdf8", fg="black", font=("Poppins SemiBold", 12),
              width=15, command=save).pack(pady=20)

def delete_student():
    selected = tree.selection()
    if not selected:
        messagebox.showerror("Error", "Select a student to delete")
        return
    username = tree.item(selected[0])["values"][0]
    with open(STUDENTS_FILE, "r") as f:
        data = json.load(f)
    if username in data:
        del data[username]
        with open(STUDENTS_FILE, "w") as f:
            json.dump(data, f, indent=4)
        refresh_table()
        messagebox.showinfo("Deleted", f"{username} deleted successfully")

# === STUDENT PANEL ===
def student_panel(username):
    win = tk.Tk()
    win.title(f"Welcome {username}")
    win.state('zoomed')
    win.config(bg="#0f172a")

    tk.Label(win, text=f"Welcome, {username} 👋", bg="#0f172a", fg="#38bdf8", font=("Poppins SemiBold", 30)).pack(pady=100)
    tk.Button(win, text="Logout", bg="red", fg="white", font=("Poppins SemiBold", 14),
              width=20, command=lambda: [win.destroy(), login_window()]).pack(pady=20)
    win.mainloop()


if __name__ == "__main__":
    login_window()
