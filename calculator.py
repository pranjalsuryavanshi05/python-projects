# Project 01: Interactive Calculator & Unit Converter

# Function for valid number input
def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Invalid input! Please enter a number.")


# Basic Arithmetic Calculator
def calculator():
    print("\n--- Basic Calculator ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        return

    a = get_number("Enter first number: ")
    b = get_number("Enter second number: ")

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b == 0:
            print("Error! Cannot divide by zero.")
        else:
            print("Result:", a / b)


# Unit Converter
def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometer to Miles")
    print("2. Miles to Kilometer")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")

    choice = input("Enter your choice: ")
    value = get_number("Enter value: ")

    if choice == "1":
        print("Miles:", value * 0.621371)

    elif choice == "2":
        print("Kilometers:", value / 0.621371)

    elif choice == "3":
        print("Fahrenheit:", (value * 9/5) + 32)

    elif choice == "4":
        print("Celsius:", (value - 32) * 5/9)

    else:
        print("Invalid choice!")


# Currency Converter
def currency_converter():
    print("\n--- Currency Converter ---")
    print("1. INR to Other Currency")
    print("2. Other Currency to INR")

    choice = input("Enter your choice: ")

    amount = get_number("Enter amount: ")
    rate = get_number("Enter exchange rate (1 INR = how many units?): ")

    if rate <= 0:
        print("Exchange rate must be greater than zero.")
        return

    if choice == "1":
        print("Converted Amount:", amount * rate)

    elif choice == "2":
        print("Converted Amount:", amount / rate)

    else:
        print("Invalid choice!")


# Main Menu
def main():
    while True:
        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print(" & UNIT CONVERTER")
        print("================================")
        print("1. Basic Calculator")
        print("2. Unit Converter")
        print("3. Currency Converter")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculator()

        elif choice == "2":
            unit_converter()

        elif choice == "3":
            currency_converter()

        elif choice == "4":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start Program
if __name__ == "__main__":
    main()