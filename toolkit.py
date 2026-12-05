
# Personal Mini-Toolkit
# This program provides three useful tools.

def calculator():
    # A simple calculator for two numbers
    print("\n--- Simple Calculator ---")
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    operation = input("Choose an operation: ")

    if operation == "1":
        print(f"Answer: {num1 + num2}")
    elif operation == "2":
        print(f"Answer: {num1 - num2}")
    elif operation == "3":
        print(f"Answer: {num1 * num2}")
    elif operation == "4":
        if num2 != 0:
            print(f"Answer: {num1 / num2}")
        else:
            print("You cannot divide by zero.")
    else:
        print("Invalid operation. Please try again.")


def todo_list():
    # A list that allows users to manage their tasks
    tasks = []

    while True:
        print("\n--- To-Do List ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task added: {task}")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your to-do list is empty.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")
                task_number = input("Enter the task number to remove: ")
                if task_number.isdigit():
                    task_number = int(task_number)
                    if 1 <= task_number <= len(tasks):
                        removed = tasks.pop(task_number - 1)
                        print(f"Removed: {removed}")
                    else:
                        print("That task number does not exist.")
                else:
                    print("Please enter a valid number.")

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please try again.")


def number_checker():
    # Checks whether a number is positive, negative or zero
    print("\n--- Number Checker ---")
    number = float(input("Enter a number: "))

    if number > 0:
        print(f"{number} is a positive number.")
    elif number < 0:
        print(f"{number} is a negative number.")
    else:
        print("The number is zero.")


# Main menu: keeps running until the user chooses Quit
print("Welcome to My Personal Mini-Toolkit!")

while True:
    print("\nPlease choose a tool:")
    print("1. Simple Calculator")
    print("2. To-Do List")
    print("3. Number Checker")
    print("4. Quit")

    choice = input("Enter your choice: ")

    if choice == "1":
        calculator()
    elif choice == "2":
        todo_list()
    elif choice == "3":
        number_checker()
    elif choice == "4":
        print("Thank you for using my toolkit. Goodbye!")
        break
    else:
        print("Sorry, that is not a valid choice. Please try again.")
