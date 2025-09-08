import tkinter as tk
import math

# Function to handle button clicks
def on_click(button_text):
    if button_text == "=":
        try:
            expression = entry.get()
            result = str(eval(expression))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
            history_list.insert(tk.END, expression + " = " + result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif button_text == "C":
        entry.delete(0, tk.END)
    elif button_text == "π":
        entry.insert(tk.END, str(math.pi))
    else:
        entry.insert(tk.END, button_text)

# Main window
root = tk.Tk()
root.title("Calculator")
root.geometry("380x520")
root.resizable(False, False)
root.configure(bg="#1b4332")  # dark green background

# Header label
header = tk.Label(root, text="Calculator App developed by: Siddiqa", font=("Arial", 13, "bold"), fg="#9d4edd", bg="#1b4332")
header.pack(pady=5)

# Entry widget
entry = tk.Entry(root, width=20, font=("Arial", 20), borderwidth=3, relief="ridge", justify="right", bg="#38a3a5", fg="white")
entry.pack(pady=10)

# Frame for buttons
button_frame = tk.Frame(root, bg="#1b4332")
button_frame.pack()

# Buttons layout
buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
    ("C", 5, 0), ("%", 5, 1), ("π", 5, 2)
]

# Create buttons with themed colors
for (text, row, col) in buttons:
    button = tk.Button(button_frame, text=text, width=6, height=2, font=("Arial", 14, "bold"),
                       bg="#9d4edd", fg="white", activebackground="#38a3a5", activeforeground="white",
                       command=lambda t=text: on_click(t))
    button.grid(row=row, column=col, padx=5, pady=5)

# History label
history_label = tk.Label(root, text="History", font=("Arial", 12, "bold"), fg="#38a3a5", bg="#1b4332")
history_label.pack(pady=5)

# Listbox for history
history_list = tk.Listbox(root, width=32, height=7, font=("Arial", 12), bg="#2d6a4f", fg="white")
history_list.pack(pady=5)

# Run the main loop
root.mainloop()
