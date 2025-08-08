import tkinter as tk
from tkinter import ttk, messagebox

import db
import products_tab
import customers_tab
import manage_products_tab
import sales_history_tab
import stock_tab
import menu_bar

EMPLOYEE_PASSWORD = "factory123"

# ========== MAIN APP ==========
def open_main_app():
    db.init_db()
    root = tk.Tk()
    root.title("Factory Management System")
    root.geometry("1000x600")

    # Create menu
    menu_bar.create_menu(root)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    products_tab.create(notebook)
    customers_tab.create(notebook)
    manage_products_tab.create(notebook)
    sales_history_tab.create(notebook)
    stock_tab.create(notebook)

    root.mainloop()

# ========== LOGIN ==========
def show_login():
    login = tk.Tk()
    login.title("Login")
    login.geometry("300x180")
    login.resizable(False, False)

    tk.Label(login, text="\U0001F510 Enter Password", font=("Arial", 14)).pack(pady=15)
    password_entry = tk.Entry(login, show="*", width=25)
    password_entry.pack(pady=5)
    password_entry.focus()

    def check():
        if password_entry.get() == EMPLOYEE_PASSWORD:
            login.destroy()
            open_main_app()
        else:
            messagebox.showerror("Access Denied", "Incorrect password.")

    tk.Button(login, text="Login", command=check).pack(pady=15)
    login.mainloop()

# Run the app
if __name__ == "__main__":
    show_login()
