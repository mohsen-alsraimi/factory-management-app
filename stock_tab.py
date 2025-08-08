from tkinter import ttk
import sqlite3

def load_table(tree, query, columns):
    tree.delete(*tree.get_children())
    conn = sqlite3.connect("factory.db")
    cursor = conn.cursor()
    cursor.execute(query)
    for row in cursor.fetchall():
        tree.insert("", "end", values=row)
    conn.close()

def create(notebook):
    tab = ttk.Frame(notebook)
    notebook.add(tab, text="\U0001F9EE Current Stock")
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
