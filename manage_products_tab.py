import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import qrcode
import os

ADMIN_PASSWORD = "admin123"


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
            button_frame.pack(pady=5)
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

    button_frame = tk.Frame(tab)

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

    def generate_qr():
        selected = tree.selection()
        if not selected:
            messagebox.showerror("No Selection", "Select a product to generate QR code.")
            return
        item = tree.item(selected[0])['values']
        data = f"Product ID: {item[0]}\nName: {item[1]}\nDate Made: {item[2]}\nWarranty: {item[3]}\nPrice: {item[4]}"
        img = qrcode.make(data)
        if not os.path.exists("qrcodes"):
            os.makedirs("qrcodes")
        filepath = f"qrcodes/product_{item[0]}.png"
        img.save(filepath)
        messagebox.showinfo("QR Code", f"QR Code saved to {filepath}")

    tk.Button(button_frame, text="Add", command=add).grid(row=0, column=0, padx=5)
    tk.Button(button_frame, text="Update", command=update).grid(row=0, column=1, padx=5)
    tk.Button(button_frame, text="Delete", command=delete).grid(row=0, column=2, padx=5)
    tk.Button(button_frame, text="Generate QR", command=generate_qr).grid(row=0, column=3, padx=5)
