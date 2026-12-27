import datetime
import time
import random
import string
import uuid
import importlib
from my_toolkit import file_ops, math_utils

def datetime_menu():
    while True:
        print("\nDatetime and Time Operations:")
        print("1. Display current date and time")
        print("2. Calculate difference between two dates/times")
        print("3. Format date into custom format")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            now = datetime.datetime.now()
            print("Current Date and Time:", now.strftime("%Y-%m-%d %H:%M:%S"))

        elif choice == '2':
            d1 = input("Enter the first date (YYYY-MM-DD): ")
            d2 = input("Enter the second date (YYYY-MM-DD): ")
            date1 = datetime.datetime.strptime(d1, "%Y-%m-%d")
            date2 = datetime.datetime.strptime(d2, "%Y-%m-%d")
            diff = abs((date2 - date1).days)
            print(f"Difference: {diff} days")

        elif choice == '3':
            now = datetime.datetime.now()
            fmt = input("Enter format (e.g., %d-%m-%Y or %B %d, %Y): ")
            print("Formatted Date:", now.strftime(fmt))

        elif choice == '4':
            input("Press Enter to START stopwatch...")
            start = time.time()
            input("Press Enter to STOP stopwatch...")
            elapsed = time.time() - start
            print(f"Elapsed time: {elapsed:.2f} seconds")

        elif choice == '5':
            seconds = int(input("Enter countdown seconds: "))
            while seconds > 0:
                print(f"Time left: {seconds}s", end="\r")
                time.sleep(1)
                seconds -= 1
            print("Time's up!          ")

        elif choice == '6':
            break
        else:
            print("Invalid choice. Try again.")
        print("=" * 30)

def math_menu():
    while True:
        print("\nMathematical Operations:")
        print("1. Calculate Factorial")
        print("2. Solve Compound Interest")
        print("3. Trigonometric Calculations")
        print("4. Area of Geometric Shapes")
        print("5. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            num = int(input("Enter a number: "))
            print("Factorial:", math_utils.calculate_factorial(num))

        elif choice == '2':
            p = float(input("Enter principal amount: "))
            r = float(input("Enter rate of interest (in %): "))
            t = float(input("Enter time (in years): "))
            print(f"Compound Interest: {math_utils.compound_interest(p, r, t):.2f}")

        elif choice == '3':
            angle = float(input("Enter angle in degrees: "))
            math_utils.trig_calculations(angle)

        elif choice == '4':
            print("a. Circle  b. Rectangle  c. Triangle")
            shape = input("Choose shape (a/b/c): ").lower()
            if shape == 'a':
                r = float(input("Enter radius: "))
                print("Area of Circle:", math_utils.area_of_circle(r))
            elif shape == 'b':
                l = float(input("Enter length: "))
                w = float(input("Enter width: "))
                print("Area of Rectangle:", math_utils.area_of_rectangle(l, w))
            elif shape == 'c':
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                print("Area of Triangle:", math_utils.area_of_triangle(b, h))

        elif choice == '5':
            break
        else:
            print("Invalid choice. Try again.")
        print("=" * 30)

def random_menu():
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Create Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            low = int(input("Enter minimum value: "))
            high = int(input("Enter maximum value: "))
            print("Random Number:", random.randint(low, high))

        elif choice == '2':
            count = int(input("How many numbers in the list? "))
            rand_list = [random.randint(1, 100) for _ in range(count)]
            print("Random List:", rand_list)

        elif choice == '3':
            length = int(input("Enter password length: "))
            chars = string.ascii_letters + string.digits + "!@#$%^&*"
            password = "".join(random.choice(chars) for _ in range(length))
            print("Generated Password:", password)

        elif choice == '4':
            otp = random.randint(100000, 999999)
            print("Generated 6-digit OTP:", otp)

        elif choice == '5':
            break
        else:
            print("Invalid choice. Try again.")
        print("=" * 30)


def file_menu():
    while True:
        print("\nFile Operations:")
        print("1. Create a new file")
        print("2. Write to a file")
        print("3. Read from a file")
        print("4. Append to a file")
        print("5. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter file name: ")
            file_ops.create_file(name)

        elif choice == '2':
            name = input("Enter file name: ")
            data = input("Enter data to write: ")
            file_ops.write_file(name, data)

        elif choice == '3':
            name = input("Enter file name: ")
            file_ops.read_file(name)

        elif choice == '4':
            name = input("Enter file name: ")
            data = input("Enter data to append: ")
            file_ops.append_file(name, data)

        elif choice == '5':
            break
        else:
            print("Invalid choice. Try again.")
        print("=" * 30)


def explore_module():
    print("\nExplore Module Attributes:")
    mod_name = input("Enter module name to explore (e.g., math, random, datetime): ")
    try:
        mod = importlib.import_module(mod_name)
        print(f"Available Attributes in {mod_name} module:")
        print(dir(mod))
    except ModuleNotFoundError:
        print(f"Error: Module '{mod_name}' not found.")
    print("=" * 30)

# Main Menu Loop
def main():
    while True:
        print("\n" + "=" * 30)
        print("Welcome to Multi-Utility Toolkit")
        print("=" * 30)
        print("Choose an option:")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations (Custom Module)")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("=" * 30)
        choice = input("Enter your choice: ")

        if choice == '1':
            datetime_menu()
        elif choice == '2':
            math_menu()
        elif choice == '3':
            random_menu()
        elif choice == '4':
            print("\nGenerate Unique Identifiers:")
            print("Generated UUID:", uuid.uuid4())
            print("=" * 30)
        elif choice == '5':
            file_menu()
        elif choice == '6':
            explore_module()
        elif choice == '7':
            print("Thank you for using Multi-Utility Toolkit. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
