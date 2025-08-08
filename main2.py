import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

EMPLOYEE_PASSWORD = "factory123"
ADMIN_PASSWORD = "admin123"

# ========== DATABASE SETUP ==========
def init_db():
    conn = sqlite3.connect("factory.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        date_made TEXT,
        warranty_period TEXT,
        price REAL
    )""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        phone TEXT,
        id_number TEXT,
        email TEXT
    )""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        customer_name TEXT,
        date_sold TEXT,
        FOREIGN KEY(product_id) REFERENCES products(id)
    )""")
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS stock (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_id INTEGER,
        quantity INTEGER,
        FOREIGN KEY(product_id) REFERENCES products(id)
    )""")
    conn.commit()
    conn.close()

# ========== UTILS ========== 
def load_table(tree, query, columns):
    tree.delete(*tree.get_children())
    conn = sqlite3.connect("factory.db")
    cursor = conn.cursor()
    cursor.execute(query)
    for row in cursor.fetchall():
        tree.insert("", "end", values=row)
    conn.close()

# ========== MENU PLACEHOLDERS ==========
def show_growth_rate():
    win = tk.Toplevel()
    win.title("📈 Growth Rate")
    win.geometry("300x200")
    tk.Label(win, text="Growth Rate analysis will appear here.").pack(pady=20)

def show_rating():
    win = tk.Toplevel()
    win.title("⭐ Rating")
    win.geometry("300x200")
    tk.Label(win, text="Rating submission/view will appear here.").pack(pady=20)

def show_comments():
    win = tk.Toplevel()
    win.title("💬 Comments")
    win.geometry("300x200")
    tk.Label(win, text="Comments section will appear here.").pack(pady=20)

# ========== GUI TABS ==========
def create_products_tab(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="📦 Products")
    columns = ("ID", "Name", "Date Made", "Warranty", "Price")
    tree = ttk.Treeview(tab, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
    tree.pack(fill="both", expand=True)
    load_table(tree, "SELECT * FROM products", columns)

def create_customers_tab(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="👥 Customers")

    form = tk.Frame(tab)
    form.pack(pady=10)

    labels = ["Name", "Phone", "ID Number", "Email"]
    entries = [tk.Entry(form) for _ in labels]

    for i, (label, entry) in enumerate(zip(labels, entries)):
        tk.Label(form, text=label).grid(row=i//2, column=(i%2)*2)
        entry.grid(row=i//2, column=(i%2)*2+1, padx=5)

    tree = ttk.Treeview(tab, columns=("ID", *labels), show="headings")
    for col in tree["columns"]:
        tree.heading(col, text=col)
    tree.pack(fill="both", expand=True, pady=10)

    def add_customer():
        values = [e.get() for e in entries]
        if not values[0] or not values[1]:
            messagebox.showerror("Error", "Name and Phone required")
            return
        conn = sqlite3.connect("factory.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO customers (name, phone, id_number, email) VALUES (?, ?, ?, ?)", values)
        conn.commit()
        conn.close()
        load_table(tree, "SELECT * FROM customers", tree["columns"])
        for e in entries: e.delete(0, tk.END)

    def delete_customer():
        selected = tree.selection()
        if not selected: return
        cid = tree.item(selected[0])['values'][0]
        conn = sqlite3.connect("factory.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM customers WHERE id = ?", (cid,))
        conn.commit()
        conn.close()
        load_table(tree, "SELECT * FROM customers", tree["columns"])

    tk.Button(form, text="Add", command=add_customer).grid(row=2, column=1, pady=5)
    tk.Button(tab, text="Delete Selected", command=delete_customer).pack()

    load_table(tree, "SELECT * FROM customers", tree["columns"])

def create_manage_products_tab(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="🛠 Manage Products")

    form_frame = tk.Frame(tab)
    tree = ttk.Treeview(tab, columns=("ID", "Name", "Date Made", "Warranty", "Price"), show="headings")
    for col in tree["columns"]:
        tree.heading(col, text=col)
    tree.pack(fill="both", expand=True, pady=5)

    def unlock():
        if pw_entry.get() == ADMIN_PASSWORD:
            pw_frame.destroy()
            form_frame.pack(pady=10)
            load_table(tree, "SELECT * FROM products", tree["columns"])
        else:
            messagebox.showerror("Error", "Wrong admin password")

    pw_frame = tk.Frame(tab)
    pw_frame.pack(pady=30)
    tk.Label(pw_frame, text="Enter Admin Password:").pack()
    pw_entry = tk.Entry(pw_frame, show="*")
    pw_entry.pack(pady=5)
    tk.Button(pw_frame, text="Unlock", command=unlock).pack()

    labels = ["Name", "Date Made", "Warranty", "Price"]
    entries = [tk.Entry(form_frame) for _ in labels]
    for i, (label, entry) in enumerate(zip(labels, entries)):
        tk.Label(form_frame, text=label).grid(row=i, column=0)
        entry.grid(row=i, column=1)

    def add():
        vals = [e.get() for e in entries]
        try: float(vals[3])
        except: messagebox.showerror("Error", "Invalid price"); return
        conn = sqlite3.connect("factory.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO products (name, date_made, warranty_period, price) VALUES (?, ?, ?, ?)", vals)
        conn.commit()
        conn.close()
        load_table(tree, "SELECT * FROM products", tree["columns"])

    def update():
        selected = tree.selection()
        if not selected: return
        pid = tree.item(selected[0])['values'][0]
        vals = [e.get() for e in entries]
        conn = sqlite3.connect("factory.db")
        cursor = conn.cursor()
        cursor.execute("UPDATE products SET name=?, date_made=?, warranty_period=?, price=? WHERE id=?", (*vals, pid))
        conn.commit()
        conn.close()
        load_table(tree, "SELECT * FROM products", tree["columns"])

    def delete():
        selected = tree.selection()
        if not selected: return
        pid = tree.item(selected[0])['values'][0]
        conn = sqlite3.connect("factory.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE id=?", (pid,))
        conn.commit()
        conn.close()
        load_table(tree, "SELECT * FROM products", tree["columns"])

    tk.Button(form_frame, text="Add", command=add).grid(row=4, column=0, pady=5)
    tk.Button(form_frame, text="Update", command=update).grid(row=4, column=1, pady=5)
    tk.Button(form_frame, text="Delete", command=delete).grid(row=4, column=2, pady=5)

def create_sales_history_tab(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="📊 Sales History")
    columns = ("Product ID", "Product Name", "Customer", "Date Sold")
    tree = ttk.Treeview(tab, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
    tree.pack(fill="both", expand=True)

    query = """
        SELECT s.id, s.product_id, p.name, s.customer_name, s.date_sold
        FROM sales s
        JOIN products p ON s.product_id = p.id
    """
    load_table(tree, query, columns)

def create_stock_tab(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="🧮 Current Stock")
    columns = ("Stock ID", "Product ID", "Product Name", "Quantity")
    tree = ttk.Treeview(tab, columns=columns, show="headings")
    for col in columns:
        tree.heading(col, text=col)
    tree.pack(fill="both", expand=True)

    query = """
        SELECT stock.id, stock.product_id, products.name, stock.quantity
        FROM stock
        JOIN products ON stock.product_id = products.id
    """
    load_table(tree, query, columns)

# ========== MAIN APP ==========
def open_main_app():
    init_db()
    root = tk.Tk()
    root.title("Factory Management System")
    root.geometry("1000x600")

    # Menu
    menubar = tk.Menu(root)
    insights_menu = tk.Menu(menubar, tearoff=0)
    insights_menu.add_command(label="📈 Growth Rate", command=show_growth_rate)
    insights_menu.add_command(label="⭐ Rating", command=show_rating)
    insights_menu.add_command(label="💬 Comments", command=show_comments)
    menubar.add_cascade(label="📊 Insights", menu=insights_menu)
    root.config(menu=menubar)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    create_products_tab(notebook)
    create_customers_tab(notebook)
    create_manage_products_tab(notebook)
    create_sales_history_tab(notebook)
    create_stock_tab(notebook)

    root.mainloop()

# ========== LOGIN ==========
def show_login():
    login = tk.Tk()
    login.title("Login")
    login.geometry("300x180")
    login.resizable(False, False)

    tk.Label(login, text="🔐 Enter Password", font=("Arial", 14)).pack(pady=15)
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

# ========== START APP ==========
if __name__ == "__main__":
    show_login()
