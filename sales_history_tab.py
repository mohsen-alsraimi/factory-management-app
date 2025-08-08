import tkinter as tk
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
    notebook.add(tab, text="\U0001F4CA Sales History")
    columns = ("Sale ID", "Product ID", "Product Name", "Customer", "Date Sold")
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
