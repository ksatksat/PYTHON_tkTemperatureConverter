import tkinter as tk# Folder: tkTemperatureConverter | File tempCon.py
from tkinter import messagebox

class TemperatureConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Temperature Converter")
        self.root.geometry("400x200")
        self.root.resizable(False, False)

        # Input entry
        self.entry = tk.Entry(self.root, width=10)
        self.entry.grid(row=0, column=1, padx=10, pady=20)

        # From unit dropdown
        units = ["Celsius", "Fahrenheit", "Kelvin"]
        self.from_var = tk.StringVar(value=units[0])
        self.to_var = tk.StringVar(value=units[1])

        tk.Label(self.root, text="Value:").grid(row=0, column=0)
        tk.OptionMenu(self.root, self.from_var, *units).grid(row=0, column=2)
        tk.Label(self.root, text=" to ").grid(row=0, column=3)
        tk.OptionMenu(self.root, self.to_var, *units).grid(row=0, column=4)

        # Convert button
        self.convert_btn = tk.Button(self.root, text="Convert", command=self.convert)
        self.convert_btn.grid(row=1, column=0, columnspan=5, pady=10)

        # Result label
        self.result_label = tk.Label(self.root, text="Result: ", font=("Helvetica", 14))
        self.result_label.grid(row=2, column=0, columnspan=5, pady=10)

    def convert(self):
        try:
            value = float(self.entry.get())
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a numeric value.")
            return

        from_unit = self.from_var.get()
        to_unit = self.to_var.get()
        result = self.convert_temp(value, from_unit, to_unit)
        if result is None:
            messagebox.showinfo("No conversion", "Please select different units to convert.")
        else:
            self.result_label.config(text=f"Result: {result:.2f} {to_unit}")

    def convert_temp(self, value, from_unit, to_unit):
        # Convert input to Celsius first
        if from_unit == to_unit:
            return None
        if from_unit == "Celsius":
            c = value
        elif from_unit == "Fahrenheit":
            c = (value - 32) * 5/9
        elif from_unit == "Kelvin":
            c = value - 273.15
        
        # Convert Celsius to target
        if to_unit == "Celsius":
            return c
        elif to_unit == "Fahrenheit":
            return (c * 9/5) + 32
        elif to_unit == "Kelvin":
            return c + 273.15

if __name__ == "__main__":
    root = tk.Tk()
    app = TemperatureConverter(root)
    root.mainloop()
