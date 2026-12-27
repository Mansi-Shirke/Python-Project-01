"""
Interactive Calculator & Unit Converter
Project 1 - Python Programming Internship

Features:
1. Addition
2. Subtraction
3. Multiplication
4. Division (with zero-division protection)
5. Unit conversions:
   - Kilometres to miles
   - Celsius to Fahrenheit
   - Kilograms to pounds
6. Quit
"""

# Conversion factors are stored here so they are easy to update.
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462,
}


# Keep asking until the user enters a valid number.
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number (for example, 12 or 3.5).")


# Calculator operation functions.
def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiply(a, b):
    """Return the product of two numbers."""
    return a * b


def divide(a, b):
    """Divide two numbers, safely handling division by zero."""
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions.
def kilometres_to_miles(kilometres):
    """Convert kilometres into miles."""
    return kilometres * CONVERSION_FACTORS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    """Convert Celsius into Fahrenheit."""
    return (celsius * 9 / 5) + 32


def kilograms_to_pounds(kilograms):
    """Convert kilograms into pounds."""
    return kilograms * CONVERSION_FACTORS["kg_to_pounds"]


# Show the unit-conversion menu and perform the selected conversion.
def convert_units():
    while True:
        print("\n--- Unit Converter ---")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose a conversion (1-4): ").strip()

        if choice == "1":
            value = read_number("Enter distance in kilometres: ")
            print(f"{value:g} km = {kilometres_to_miles(value):.4f} miles")
        elif choice == "2":
            value = read_number("Enter temperature in Celsius: ")
            print(f"{value:g} °C = {celsius_to_fahrenheit(value):.2f} °F")
        elif choice == "3":
            value = read_number("Enter weight in kilograms: ")
            print(f"{value:g} kg = {kilograms_to_pounds(value):.4f} pounds")
        elif choice == "4":
            return
        else:
            print("Please choose an option from 1 to 4.")


# Main menu loop: keep running until the user chooses Quit.
def main():
    while True:
        print("\n===== Interactive Calculator & Unit Converter =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Convert Units")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Thank you for using the calculator. Goodbye!")
            break

        if choice in ("1", "2", "3", "4"):
            first_number = read_number("Enter the first number: ")
            second_number = read_number("Enter the second number: ")

            if choice == "1":
                result = add(first_number, second_number)
            elif choice == "2":
                result = subtract(first_number, second_number)
            elif choice == "3":
                result = multiply(first_number, second_number)
            else:
                result = divide(first_number, second_number)

            print("Result:", result)

        elif choice == "5":
            convert_units()

        else:
            print("Invalid choice. Please select a number from 1 to 6.")


# Run main() only when this file is executed directly.
if __name__ == "__main__":
    main()
