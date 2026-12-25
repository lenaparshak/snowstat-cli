"""Новогодний графический интерфейс SnowStat."""
import tkinter as tk
from src.snowstat import Dataset

def calculate() -> None:
    """Считывает числа и выводит статистику."""
    try:
        s = Dataset.from_string(text_in.get("1.0", tk.END))()
        res = (
            f"❄️ Количество: {int(s['count'])}\n"
            f"📊 Среднее: {s['mean']:.2f}\n"
            f"🎯 Медиана: {s['median']:.2f}\n"
            f"📉 Минимум: {s['min']:.2f}\n"
            f"📈 Максимум: {s['max']:.2f}\n"
            f"📏 Размах: {s['range']:.2f}\n\n"
            f"🎅 С Новым годом! 🎄"
        )
    except Exception as exc:
        res = f"⚠️ Ошибка ввода: {exc}"

    text_out.config(state="normal")
    text_out.delete("1.0", tk.END)
    text_out.insert("1.0", res)
    text_out.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("❄️ SnowStat — Новогодний калькулятор статистики 🎄")
    root.geometry("380x480")
    root.configure(bg="#eaf4ff")

    tk.Label(
        root,
        text="🎄 SnowStat — Калькулятор статистики 🎅",
        font=("Segoe UI", 12, "bold"),
        bg="#eaf4ff",
        fg="#1a3d6d",
    ).pack(pady=(10, 4))

    tk.Label(
        root,
        text="❄️ Введите числа (через пробел или с новой строки):",
        bg="#eaf4ff",
        fg="#1a3d6d",
    ).pack(pady=2)

    text_in = tk.Text(root, height=5, font=("Consolas", 11))
    text_in.pack(padx=10, fill="x")
    text_in.insert("1.0", "12.5 15.3 14.8 100.0 13.9 14.2")

    tk.Button(
        root,
        text="❄️ Посчитать статистику ❄️",
        command=calculate,
        bg="#2b7a4b",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        padx=10,
        pady=5,
    ).pack(pady=10)

    text_out = tk.Text(
        root,
        height=9,
        state="disabled",
        bg="#ffffff",
        fg="#1a3d6d",
        font=("Consolas", 11),
    )
    text_out.pack(padx=10, pady=(0, 10), fill="both", expand=True)

    root.mainloop()