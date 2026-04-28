import tkinter as tk

def calculate_product():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        product = num1 * num2

        result_display.delete("1.0", tk.END)
        result_display.insert(tk.END, f"The product is: {product}")
    except ValueError:
        result_display.delete("1.0", tk.END)
        result_display.insert(tk.END, "Error: Please enter valid numbers.")

root = tk.Tk()
root.title("Getting Started with Widgets")
root.geometry("400x300")
desc_label = tk.Label(root, text="This app calculates the product of two numbers.", font=("Arial", 10, "italic"))
desc_label.pack(pady=10)
label1 = tk.Label(root, text="Enter first number:")
label1.pack()
entry1 = tk.Entry(root)
entry1.pack(pady=5)
label2 = tk.Label(root, text="Enter second number:")
label2.pack()
entry2 = tk.Entry(root)
entry2.pack(pady=5)
calc_button = tk.Button(root, text="Calculate Product", command=calculate_product, bg="#4CAF50", fg="white")
calc_button.pack(pady=10)
result_display = tk.Text(root, height=2, width=30)
result_display.pack(pady=5)

root.mainloop()