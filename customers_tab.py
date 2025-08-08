import tkinter as tk
from tkinter import ttk, messagebox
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
    notebook.add(tab, text="\U0001F465 Customers")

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
