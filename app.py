import tkinter as tk
from tkinter import ttk, filedialog, messagebox


def create_gui():
    root = tk.Tk()
    root.title("Video Player")
    root.resizable(False, False)
    main_frame = tk.Frame(root)
    main_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
    label = tk.Label(main_frame, text="Media Player Vision — playlist desk coming soon", font=("Arial", 12))
    label.pack()
    root.mainloop()


if __name__ == "__main__":
    create_gui()
