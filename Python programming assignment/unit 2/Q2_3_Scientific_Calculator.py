
import math

# Custom Exception
class NegativeSqrtError(Exception):
    pass


# Calculation History
history = []


# Calculator Functions

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def power(a, b):
    return math.pow(a, b)


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Cannot calculate square root of a negative number.")
    return math.sqrt(a)


def logarithm(a):
    if a <= 0:
        raise ValueError("Logarithm requires a positive number.")
    return math.log(a)


def sine(a):
    return math.sin(math.radians(a))


def cosine(a):
    return math.cos(math.radians(a))


def tangent(a):
    return math.tan(math.radians(a))


# Main Calculator

while True:

    print("\n===== SCIENTIFIC CALCULATOR =====")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. View History")
    print("12. Exit")

    status = "FAILED"

    try:

        choice = int(input("Enter your choice: "))

        if choice == 12:
            print("Calculator closed.")
            break

        if choice == 11:

            if not history:
                print("No calculation history available.")

            else:
                print("\n----- CALCULATION HISTORY -----")

                for record in history:
                    print(record)

        elif choice >= 1 and choice <= 10:

            a = float(input("Enter first number: "))

            if choice <= 5:
                b = float(input("Enter second number: "))

            if choice == 1:
                result = add(a, b)
                operation = "Addition"

            elif choice == 2:
                result = subtract(a, b)
                operation = "Subtraction"

            elif choice == 3:
                result = multiply(a, b)
                operation = "Multiplication"

            elif choice == 4:
                result = divide(a, b)
                operation = "Division"

            elif choice == 5:
                result = power(a, b)
                operation = "Power"

            elif choice == 6:
                result = square_root(a)
                operation = "Square Root"

            elif choice == 7:
                result = logarithm(a)
                operation = "Logarithm"

            elif choice == 8:
                result = sine(a)
                operation = "Sine"

            elif choice == 9:
                result = cosine(a)
                operation = "Cosine"

            elif choice == 10:
                result = tangent(a)
                operation = "Tangent"

            print("Result:", result)

        else:
            raise ValueError("Invalid menu choice.")

    except ValueError as e:

        print("Value Error:", e)

    except ZeroDivisionError:

        print("Error: Cannot divide by zero.")

    except OverflowError:

        print("Error: Calculation result is too large.")

    except NegativeSqrtError as e:

        print("Custom Error:", e)

    else:

        if choice >= 1 and choice <= 10:

            history.append({
                "Operation": operation,
                "Input": (a, b) if choice <= 5 else a,
                "Result": result
            })

            status = "SUCCESS"

    finally:

        print("Audit Status:", status)
        print("Operation completed.")