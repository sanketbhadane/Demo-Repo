import customtkinter as ctk
from tkinter import messagebox

from Calculator import add, subtract, multiply, divide


class CalculatorGUI:

    def __init__(self):

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.window = ctk.CTk()
        self.window.title("🧮 Virtual Calculator")
        self.window.geometry("450x650")
        self.window.resizable(False, False)

        # ---------------- Title ----------------

        title = ctk.CTkLabel(
            self.window,
            text="🧮 Virtual Calculator",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=20)

        # ---------------- First Number ----------------

        self.entry1 = ctk.CTkEntry(
            self.window,
            width=320,
            height=40,
            placeholder_text="Enter First Number"
        )
        self.entry1.pack(pady=10)

        # ---------------- Second Number ----------------

        self.entry2 = ctk.CTkEntry(
            self.window,
            width=320,
            height=40,
            placeholder_text="Enter Second Number"
        )
        self.entry2.pack(pady=10)

        # ---------------- Result ----------------

        self.result_label = ctk.CTkLabel(
            self.window,
            text="Result : ",
            font=("Arial", 20, "bold")
        )
        self.result_label.pack(pady=15)

        # ---------------- Buttons ----------------

        button_frame = ctk.CTkFrame(self.window)
        button_frame.pack(pady=10)

        add_btn = ctk.CTkButton(
            button_frame,
            text="Add (+)",
            width=150,
            command=self.addition
        )
        add_btn.grid(row=0, column=0, padx=10, pady=10)

        sub_btn = ctk.CTkButton(
            button_frame,
            text="Subtract (-)",
            width=150,
            command=self.subtraction
        )
        sub_btn.grid(row=0, column=1, padx=10, pady=10)

        mul_btn = ctk.CTkButton(
            button_frame,
            text="Multiply (×)", 
            width=150,
            command=self.multiplication
        )
        mul_btn.grid(row=1, column=0, padx=10, pady=10)

        div_btn = ctk.CTkButton(
            button_frame,
            text="Divide (÷)",
            width=150,
            command=self.division
        )
        div_btn.grid(row=1, column=1, padx=10, pady=10)

        clear_btn = ctk.CTkButton(
            self.window,
            text="Clear",
            width=320,
            fg_color="red",
            hover_color="darkred",
            command=self.clear
        )
        clear_btn.pack(pady=15)

        # ---------------- History ----------------

        history_title = ctk.CTkLabel(
            self.window,
            text="Calculation History",
            font=("Arial", 18, "bold")
        )
        history_title.pack()

        self.history = ctk.CTkTextbox(
            self.window,
            width=360,
            height=180
        )
        self.history.pack(pady=10)

        self.history.insert("end", "Calculator Started...\n")
        self.history.configure(state="disabled")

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

    def add_history(self, text):

        self.history.configure(state="normal")
        self.history.insert("end", text + "\n")
        self.history.see("end")
        self.history.configure(state="disabled")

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
                messagebox.showerror("Error", str(e))

    # =====================================================

    def clear(self):

        self.entry1.delete(0, "end")
        self.entry2.delete(0, "end")

        self.result_label.configure(text="Result : ")

        self.history.configure(state="normal")
        self.history.delete("1.0", "end")
        self.history.insert("end", "Calculator Cleared...\n")
        self.history.configure(state="disabled")

    # =====================================================

    def run(self):
        self.window.mainloop()