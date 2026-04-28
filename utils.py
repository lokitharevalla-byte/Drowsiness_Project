from tkinter import messagebox

def show_alert(count, ages):
    messagebox.showinfo(
        "Drowsiness Alert",
        f"Sleeping People: {count}\nAges: {ages}"
    )