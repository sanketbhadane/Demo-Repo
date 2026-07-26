def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    return a / b


def main():
    print("===================================")
    print("      Welcome to Virtual Calculator")
    print("===================================")

    try:
        num1 = int(input("Enter Number 1: "))
        num2 = int(input("Enter Number 2: "))

        print("\n========= Results =========")
        print(f"Addition       : {add(num1, num2)}")
        print(f"Subtraction    : {subtract(num1, num2)}")
        print(f"Multiplication : {multiply(num1, num2)}")
        print(f"Division       : {divide(num1, num2)}")

    except ValueError:
        print("Please enter valid integers.")
    except ZeroDivisionError as e:
        print(e)


if __name__ == "__main__":
    main()