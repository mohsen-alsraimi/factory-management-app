import tkinter as tk

def create_menu(root):
    menu_bar = tk.Menu(root)

    def show_growth_rate():
        win = tk.Toplevel(root)
        win.title("Growth Rate")
        win.geometry("300x200")
        tk.Label(win, text="Growth Rate Analytics Coming Soon...").pack(pady=50)

    def show_rating():
        win = tk.Toplevel(root)
        win.title("Rating")
        win.geometry("300x200")
        tk.Label(win, text="Rating Section Coming Soon...").pack(pady=50)

    def show_comments():
        win = tk.Toplevel(root)
        win.title("Comments")
        win.geometry("300x200")
        tk.Label(win, text="User Comments Coming Soon...").pack(pady=50)

    analysis_menu = tk.Menu(menu_bar, tearoff=0)
    analysis_menu.add_command(label="Growth Rate", command=show_growth_rate)
    analysis_menu.add_command(label="Rating", command=show_rating)
    analysis_menu.add_command(label="Comments", command=show_comments)

    menu_bar.add_cascade(label="Menu", menu=analysis_menu)
    root.config(menu=menu_bar)
