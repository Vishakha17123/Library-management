"""
Library Management System
Technologies: Python, Tkinter, SQLite
"""

import tkinter as tk
from tkinter import messagebox
import sqlite3

# Database setup
conn = sqlite3.connect("library.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY, title TEXT, author TEXT)")
conn.commit()

def add_book():
    title = entry_title.get()
    author = entry_author.get()
    if title and author:
        cursor.execute("INSERT INTO books (title, author) VALUES (?, ?)", (title, author))
        conn.commit()
        messagebox.showinfo("Success", "Book added successfully!")
    else:
        messagebox.showwarning("Input Error", "Please provide both title and author.")

# GUI setup
root = tk.Tk()
root.title("Library Management System")

tk.Label(root, text="Book Title").grid(row=0, column=0)
entry_title = tk.Entry(root)
entry_title.grid(row=0, column=1)

tk.Label(root, text="Author").grid(row=1, column=0)
entry_author = tk.Entry(root)
entry_author.grid(row=1, column=1)

tk.Button(root, text="Add Book", command=add_book).grid(row=2, column=0, columnspan=2)

root.mainloop()
