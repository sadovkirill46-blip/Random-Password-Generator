import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os

# --- Настройки ---
HISTORY_FILE = "history.json"
MIN_LENGTH = 4
MAX_LENGTH = 64

# --- Функции ---
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def generate_password():
    length = int(length_slider.get())
    use_digits = digits_var.get()
    use_letters = letters_var.get()
    use_special = special_var.get()

    if length < MIN_LENGTH or length > MAX_LENGTH:
        messagebox.showerror("Ошибка", f"Длина должна быть от {MIN_LENGTH} до {MAX_LENGTH}")
        return

    chars = ""
    if use_digits: chars += string.digits
    if use_letters: chars += string.ascii_letters
    if use_special: chars += string.punctuation

    if not chars:
        messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов")
        return

    password = ''.join(random.choices(chars, k=length))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

    # Добавляем в историю
    history = load_history()
    history.insert(0, {"password": password, "length": length})
    save_history(history)
    update_history_table()

def update_history_table():
    for i in history_table.get_children():
        history_table.delete(i)
    for item in load_history():
        history_table.insert("", "end", values=(item["password"], item["length"]))

# --- GUI ---
root = tk.Tk()
root.title("Генератор случайных паролей")
root.geometry("600x400")

# Ползунок длины пароля
tk.Label(root, text="Длина пароля:").pack(pady=5)
length_slider = tk.Scale(root, from_=MIN_LENGTH, to=MAX_LENGTH, orient=tk.HORIZONTAL, length=300)
length_slider.set(12)
length_slider.pack()

# Чекбоксы
options_frame = tk.Frame(root)
options_frame.pack(pady=10)

digits_var = tk.BooleanVar(value=True)
letters_var = tk.BooleanVar(value=True)
special_var = tk.BooleanVar(value=True)

tk.Checkbutton(options_frame, text="Цифры", variable=digits_var).pack(side=tk.LEFT, padx=5)
tk.Checkbutton(options_frame, text="Буквы", variable=letters_var).pack(side=tk.LEFT, padx=5)
tk.Checkbutton(options_frame, text="Спецсимволы", variable=special_var).pack(side=tk.LEFT, padx=5)

# Кнопка генерации и поле вывода
tk.Button(root, text="Сгенерировать", command=generate_password).pack(pady=10)
password_entry = tk.Entry(root, width=50)
password_entry.pack(pady=5)

# Таблица истории
history_frame = tk.Frame(root)
history_frame.pack(pady=10, fill=tk.BOTH, expand=True)

history_table = ttk.Treeview(history_frame, columns=("Пароль", "Длина"), show="headings")
history_table.heading("Пароль", text="Пароль")
history_table.heading("Длина", text="Длина")
history_table.column("Пароль", width=400)
history_table.column("Длина", width=100)
history_table.pack(fill=tk.BOTH, expand=True)

update_history_table()

root.mainloop()
