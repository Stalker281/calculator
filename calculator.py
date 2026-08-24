import tkinter as tk

def plus():
    first = int(entry_first_number.get())
    second = int(entry_second_number.get())
    result = first + second
    entry_first_number.delete(0, tk.END)
    entry_second_number.delete(0, tk.END)
    label_result.config(text=result)

def minus():
    first = int(entry_first_number.get())
    second = int(entry_second_number.get())
    result = first - second
    entry_first_number.delete(0, tk.END)
    entry_second_number.delete(0, tk.END)
    label_result.config(text=result)

def multiply():
    first = int(entry_first_number.get())
    second = int(entry_second_number.get())
    result = first * second
    entry_first_number.delete(0, tk.END)
    entry_second_number.delete(0, tk.END)
    label_result.config(text=result)

def divide():
    first = int(entry_first_number.get())
    second = int(entry_second_number.get())
    if second == 0:
        label_result.config(text="На ноль делить нельзя!")
        return
    result= first/second
    entry_first_number.delete(0, tk.END)
    entry_second_number.delete(0, tk.END)
    label_result.config(text=result)

root = tk.Tk()
root.title("Калькулятор")
root.geometry("400x400")
root.configure(bg="#f0f0f0")

calculator = tk.Label(root, text="Калькулятор", font=("Arial", 16, "bold"), bg="#1a3c5e", fg="#f0f0f0")
calculator.pack(pady=15)

tk.Label(root, text="Введите первое число: ", font=("Arial", 11), bg="#f0f0f0", fg="#666666").pack()
entry_first_number = tk.Entry(root, font=("Arial", 12), width=20)
entry_first_number.pack(pady=5)

tk.Label(root, text="Введите второе число: ", font=("Arial", 11), bg="#f0f0f0", fg="#666666").pack()
entry_second_number = tk.Entry(root, font=("Arial", 12), width=20)
entry_second_number.pack(pady=5)

frame_button = tk.Frame(root)
frame_button.pack(padx=5)

button1 = tk.Button(frame_button, text="+", command=plus, width=3, font=("Arial", 12, "bold"), bg="#3498db", fg="white")
button1.pack(side="left", pady=10, padx=10)

button2 = tk.Button(frame_button, text="-", command=minus, width=3, font=("Arial", 12, "bold"), bg="#3498db", fg="white")
button2.pack(side="left", pady=10, padx=10)

button3 = tk.Button(frame_button, text="*", command=multiply, width=3, font=("Arial", 12, "bold"), bg="#3498db", fg="white")
button3.pack(side="left", pady=10, padx=10)

button4 = tk.Button(frame_button, text="/", command=divide, width=3, font=("Arial", 12, "bold"), bg="#3498db", fg="white")
button4.pack(side="left", pady=10, padx=10)

label_result = tk.Label(root, text="", font=("Arial", 14, "bold"), fg="#1a3c5e")
label_result.pack(pady=15)

root.mainloop()