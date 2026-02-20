# Student Task and Expense Manager

tasks = []
expenses = []

def show_menu():
    print("\n==== Student Manager ====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Remove Task")
    print("5. Add Expense")
    print("6. View Expenses")
    print("7. Filter Expenses by Category")
    print("8. Show Expenses Above Amount")
    print("9. Exit")

while True:
    show_menu()
    choice = input("Choose an option: ")

    # --------------------
    # TASK MANAGER SECTION
    # --------------------

    if choice == "1":
        task = input("Enter assignment/task: ")
        tasks.append({"task": task, "completed": False})
        print("Task added!")

    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            for index, task in enumerate(tasks):
                status = "✔" if task["completed"] else "✘"
                print(f"{index}. {task['task']} [{status}]")

    elif choice == "3":
        index = int(input("Enter task number to mark completed: "))
        if 0 <= index < len(tasks):
            tasks[index]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    elif choice == "4":
        index = int(input("Enter task number to remove: "))
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"Removed task: {removed['task']}")
        else:
            print("Invalid task number.")

    # --------------------
    # EXPENSE TRACKER SECTION
    # --------------------

    elif choice == "5":
        item = input("Enter expense item (e.g., lunch, transport): ")
        amount = float(input("Enter amount: "))
        expenses.append((item, amount))  # tuple storage
        print("Expense added!")

    elif choice == "6":
        if not expenses:
            print("No expenses recorded.")
        else:
            for expense in expenses:
                print(f"{expense[0]} - {expense[1]}")

    elif choice == "7":
        category = input("Enter category to filter: ")
        filtered = [exp for exp in expenses if exp[0].lower() == category.lower()]
        print("Filtered Expenses:")
        for exp in filtered:
            print(f"{exp[0]} - {exp[1]}")

    elif choice == "8":
        limit = float(input("Enter minimum amount: "))
        large_expenses = [exp for exp in expenses if exp[1] > limit]
        print("Expenses above amount:")
        for exp in large_expenses:
            print(f"{exp[0]} - {exp[1]}")

    elif choice == "9":
        print("Exiting program. Goodbye!")
        break

    else:
        print("Invalid option. Try again.")