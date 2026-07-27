# 🧮 Virtual Calculator

## About the Project

This is a simple calculator application developed in Python. It provides a graphical user interface (GUI) where users can perform basic arithmetic operations such as addition, subtraction, multiplication, and division.

The project is created to practice Python programming, GUI development using CustomTkinter, and unit testing.

---

## Features

- Add two numbers
- Subtract two numbers
- Multiply two numbers
- Divide two numbers
- Handles division by zero
- User-friendly interface
- Displays calculation history
- Unit testing using Python's `unittest`

---

## Technologies Used

- Python
- CustomTkinter
- Tkinter
- unittest
- Git & GitHub

---

## Project Structure

```
Calculator/
│
├── app.py
├── Calculator.py
├── README.md
├── requirements.txt
│
├── gui/
│   ├── __init__.py
│   └── calculator_gui.py
│
└── tests/
    └── test_calculator.py
```

---

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/sanketbhadane/Calculator.git
```

### 2. Open the project folder

```bash
cd Calculator
```

### 3. Install the required package

```bash
py -m pip install customtkinter
```

### 4. Run the application

```bash
py app.py
```

---

## Run the Tests

```bash
py -m unittest discover -s tests -v
```

or

```bash
py test_calculator.py
```

---

## Future Improvements

- Scientific calculator
- Dark and Light theme
- Keyboard support
- Save calculation history
- More mathematical operations

---

## Author

**Sanket Bhadane**

---

## Thank You 

Thank you for visiting this project. If you like it, feel free to give it a ⭐ on GitHub.