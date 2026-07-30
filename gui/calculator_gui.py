import customtkinter as ctk
from tkinter import messagebox

from Calculator import (
    add,
    subtract,
    multiply,
    divide,
    modulus,
    power,
    square,
    cube,
    square_root,
    factorial,
    percentage,
    average,
    maximum,
    minimum,
    absolute,
    logarithm,
    natural_log,
    sine,
    cosine,
    tangent,
    random_number
)


class CalculatorGUI:

    def __init__(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.window = ctk.CTk()
        self.window.title("🧮 Virtual Calculator")
        self.window.geometry("700x750")
        self.window.resizable(False, False)

        title = ctk.CTkLabel(
            self.window,
            text="🧮 Virtual Calculator",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=15)

        self.entry1 = ctk.CTkEntry(
            self.window,
            width=300,
            height=40,
            placeholder_text="Enter First Number"
        )
        self.entry1.pack(pady=5)

        self.entry2 = ctk.CTkEntry(
            self.window,
            width=300,
            height=40,
            placeholder_text="Enter Second Number"
        )
        self.entry2.pack(pady=5)

        self.result_label = ctk.CTkLabel(
            self.window,
            text="Result : ",
            font=("Arial", 20, "bold")
        )
        self.result_label.pack(pady=10)

        # ================= Buttons =================

        button_frame = ctk.CTkFrame(self.window)
        button_frame.pack(pady=10)

        buttons = [

            ("Add", self.addition),
            ("Subtract", self.subtraction),
            ("Multiply", self.multiplication),

            ("Divide", self.division),
            ("Modulus", self.modulus_operation),
            ("Power", self.power_operation),

            ("Square", self.square_operation),
            ("Cube", self.cube_operation),
            ("Square Root", self.square_root_operation),

            ("Factorial", self.factorial_operation),
            ("Clear", self.clear)

        ]

        row = 0
        col = 0

        for text, command in buttons:

            btn = ctk.CTkButton(
                button_frame,
                text=text,
                width=180,
                command=command
            )

            btn.grid(
                row=row,
                column=col,
                padx=10,
                pady=10
            )

            col += 1

            if col == 3:
                row += 1
                col = 0

        history_title = ctk.CTkLabel(
            self.window,
            text="Calculation History",
            font=("Arial", 18, "bold")
        )

        history_title.pack(pady=10)

        self.history = ctk.CTkTextbox(
            self.window,
            width=600,
            height=220
        )

        self.history.pack()

        self.history.insert(
            "end",
            "Calculator Started...\n"
        )

        self.history.configure(state="disabled")

    # =====================================================
    # Get Numbers
    # =====================================================

    def get_numbers(self):
        try:
            num1 = float(self.entry1.get())
            num2 = float(self.entry2.get())
            return num1, num2

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numbers."
            )
            return None

    # =====================================================
    # Add History
    # =====================================================

    def add_history(self, text):
        self.history.configure(state="normal")
        self.history.insert("end", text + "\n")
        self.history.see("end")
        self.history.configure(state="disabled")

    # =====================================================
    # Addition
    # =====================================================

    def addition(self):

        numbers = self.get_numbers()

        if numbers:
            result = add(*numbers)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{numbers[0]} + {numbers[1]} = {result}"
            )

    # =====================================================
    # Subtraction
    # =====================================================

    def subtraction(self):

        numbers = self.get_numbers()

        if numbers:
            result = subtract(*numbers)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{numbers[0]} - {numbers[1]} = {result}"
            )

    # =====================================================
    # Multiplication
    # =====================================================

    def multiplication(self):

        numbers = self.get_numbers()

        if numbers:
            result = multiply(*numbers)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{numbers[0]} × {numbers[1]} = {result}"
            )

    # =====================================================
    # Division
    # =====================================================

    def division(self):

        numbers = self.get_numbers()

        if numbers:
            try:
                result = divide(*numbers)

                self.result_label.configure(
                    text=f"Result : {result}"
                )

                self.add_history(
                    f"{numbers[0]} ÷ {numbers[1]} = {result}"
                )

            except ZeroDivisionError as e:
                messagebox.showerror(
                    "Division Error",
                    str(e)
                )

    # =====================================================
    # Modulus
    # =====================================================

    def modulus_operation(self):

        numbers = self.get_numbers()

        if numbers:
            result = modulus(*numbers)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{numbers[0]} % {numbers[1]} = {result}"
            )

    # =====================================================
    # Power
    # =====================================================

    def power_operation(self):

        numbers = self.get_numbers()

        if numbers:
            result = power(*numbers)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{numbers[0]} ^ {numbers[1]} = {result}"
            )

    # =====================================================
    # Square
    # =====================================================

    def square_operation(self):

        try:
            num = float(self.entry1.get())

            result = square(num)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{num}² = {result}"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number."
            )

    # =====================================================
    # Cube
    # =====================================================

    def cube_operation(self):

        try:
            num = float(self.entry1.get())

            result = cube(num)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{num}³ = {result}"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number."
            )

    # =====================================================
    # Square Root
    # =====================================================

    def square_root_operation(self):

        try:
            num = float(self.entry1.get())

            result = square_root(num)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"√{num} = {result}"
            )

        except ValueError as e:
            messagebox.showerror(
                "Error",
                str(e)
            )

    # =====================================================
    # Factorial
    # =====================================================

    def factorial_operation(self):

        try:
            num = float(self.entry1.get())

            result = factorial(num)

            self.result_label.configure(
                text=f"Result : {result}"
            )

            self.add_history(
                f"{int(num)}! = {result}"
            )

        except ValueError as e:
            messagebox.showerror(
                "Error",
                str(e)
            )

    # =====================================================
    # Clear
    # =====================================================

    def clear(self):

        self.entry1.delete(0, "end")
        self.entry2.delete(0, "end")

        self.result_label.configure(
            text="Result : "
        )

        self.history.configure(state="normal")
        self.history.delete("1.0", "end")
        self.history.insert(
            "end",
            "Calculator Cleared...\n"
        )
        self.history.configure(state="disabled")

    # =====================================================
    # Run Application
    # =====================================================

    def run(self):
        self.window.mainloop()

