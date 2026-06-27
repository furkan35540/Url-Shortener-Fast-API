import tkinter as tk
from tkinter import messagebox
import random
import string

# Dictionary to store URLs
url_database = {}


def generate_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))


def shorten_url():
    long_url = url_entry.get().strip()

    if long_url == "":
        messagebox.showerror("Error", "Please enter a URL.")
        return

    short_code = generate_code()

    while short_code in url_database:
        short_code = generate_code()

    url_database[short_code] = long_url

    result_label.config(
        text=f"Short URL:\nhttps://short.ly/{short_code}"
    )


def show_original():
    code = code_entry.get().strip()

    if code in url_database:
        original_label.config(
            text=f"Original URL:\n{url_database[code]}"
        )
    else:
        original_label.config(text="URL not found.")


# Window
window = tk.Tk()
window.title("URL Shortener")
window.geometry("500x350")
window.resizable(False, False)

# Title
title = tk.Label(
    window,
    text="Python URL Shortener",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

# URL input
tk.Label(window, text="Enter Long URL").pack()

url_entry = tk.Entry(window, width=50)
url_entry.pack(pady=5)

# Shorten button
tk.Button(
    window,
    text="Shorten URL",
    command=shorten_url
).pack(pady=10)

# Result
result_label = tk.Label(
    window,
    text="Short URL will appear here.",
    fg="blue"
)
result_label.pack(pady=10)

# Search section
tk.Label(window, text="Enter Short Code").pack()

code_entry = tk.Entry(window, width=20)
code_entry.pack(pady=5)

tk.Button(
    window,
    text="Find Original URL",
    command=show_original
).pack(pady=10)

original_label = tk.Label(
    window,
    text=""
)
original_label.pack()

window.mainloop()