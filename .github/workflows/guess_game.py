import random
import tkinter as tk
from tkinter import messagebox

SECRET = random.randint(1, 100)


def check(event=None):
    text = entry.get().strip()
    if not text.lstrip("-").isdigit():
        show("Введите целое число от 1 до 100.")
        return
    guess = int(text)
    if not 1 <= guess <= 100:
        show("Число должно быть от 1 до 100.")
        return
    if guess < SECRET:
        show("Загаданное число БОЛЬШЕ.")
    elif guess > SECRET:
        show("Загаданное число МЕНЬШЕ.")
    else:
        if messagebox.askyesno(
            "Победа!",
            f"Вы угадали число {SECRET} за {attempts} "
            f"{plural(attempts)}!\n\nСыграть ещё раз?",
        ):
            restart()
        else:
            root.destroy()


def plural(n):
    if n % 10 == 1 and n % 100 != 11:
        return "попытку"
    if n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return "попытки"
    return "попыток"


def show(text):
    global attempts
    if "Загаданное число" in text or text.startswith("Введите целое"):
        attempts += 1
    result.config(text=text)
    entry.delete(0, tk.END)
    entry.focus()


def restart():
    global SECRET, attempts
    SECRET = random.randint(1, 100)
    attempts = 0
    result.config(text="Новое число загадано. Удачи!")
    entry.delete(0, tk.END)
    entry.focus()


root = tk.Tk()
root.title("Угадай число")
root.resizable(False, False)

attempts = 0

header = tk.Label(
    root,
    text="Я загадал число от 1 до 100.\nУгадайте его!",
    font=("Arial", 13, "bold"),
    justify="center",
)
header.pack(padx=20, pady=(15, 5))

entry = tk.Entry(root, font=("Arial", 14), justify="center", width=12)
entry.pack(pady=8)
entry.focus()
entry.bind("<Return>", check)

button = tk.Button(root, text="Проверить", font=("Arial", 12), width=14, command=check)
button.pack(pady=4)

result = tk.Label(root, text="Введите число и нажмите «Проверить».", font=("Arial", 11), fg="#333")
result.pack(padx=20, pady=8)

again = tk.Button(root, text="Начать заново", font=("Arial", 10), command=restart)
again.pack(pady=(0, 15))

root.mainloop()