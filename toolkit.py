
# PERSONAL MINI-TOOLKIT
# This program provides three useful tools.

# Store tasks in a list
tasks = []


# TOOL 1: SIMPLE CALCULATOR
# Performs addition, subtraction, multiplication and division.
def calculator():
    print("\n--- Simple Calculator ---")

    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        operation = input("Choose an operation (1-4): ")

        if operation == "1":
            result = num1 + num2
            print(f"The answer is: {result}")

        elif operation == "2":
            result = num1 - num2
            print(f"The answer is: {result}")

        elif operation == "3":
            result = num1 * num2
            print(f"The answer is: {result}")

        elif operation == "4":
            if num2 == 0:
                print("Sorry, you cannot divide by zero.")
            else:
                result = num1 / num2
                print(f"The answer is: {result}")

        else:
            print("Invalid operation. Please try again.")

    except ValueError:
        print("Please enter valid numbers.")


# TOOL 2: TO-DO LIST
# Allows users to add and view tasks.
def todo_list():
    while True:
        print("\n--- To-Do List ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Return to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task '{task}' added successfully!")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your task list is empty.")
            else:
                print("\nYour Tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            break

        else:
            print("Invalid choice. Please try again.")


# TOOL 3: EVEN AND ODD CHECKER
# Checks whether a number is even or odd.
def even_odd_checker():
    print("\n--- Even and Odd Checker ---")

    try:
        number = int(input("Enter a whole number: "))

        if number % 2 == 0:
            print(f"{number} is an even number.")
        else:
            print(f"{number} is an odd number.")

    except ValueError:
        print("Please enter a valid whole number.")


# MAIN PROGRAM MENU
print("Welcome to Personal Mini-Toolkit!")

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Simple Calculator")
    print("2. To-Do List")
    print("3. Even and Odd Checker")
    print("4. Quit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        calculator()

    elif choice == "2":
        todo_list()

    elif choice == "3":
        even_odd_checker()

    elif choice == "4":
        print("Thank you for using Personal Mini-Toolkit. Goodbye!")
        break

    else:
        print(f"Sorry, '{choice}' is not a valid choice. Please select 1-4.")
