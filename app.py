import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os


def add_file_to_table(tree):
    file_path = filedialog.askopenfilename()
    if file_path:
        tree.insert('', tk.END, values=('--:--:--', os.path.basename(file_path), file_path))


def create_gui():
    root = tk.Tk()
    root.title("Video Player")
    root.resizable(False, False)
    main_frame = tk.Frame(root)
    main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    columns = ('Time', 'Description', 'File Location / Event Properties')
    tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=8)
    for col in columns:
        tree.heading(col, text=col)
    tree.pack(fill=tk.BOTH, expand=True)
    tk.Button(main_frame, text="Add", command=lambda: add_file_to_table(tree)).pack(pady=8)
    root.mainloop()


if __name__ == "__main__":
    create_gui()
