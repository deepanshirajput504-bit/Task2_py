def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add task(s)")
    print("2. View tasks")
    print("3. Mark task as completed")
    print("4. Delete task")
    print("5. Exit")


def view_tasks(tasks, completed):
    if not tasks:
        print("No tasks available.")
        return

    for i in range(len(tasks)):
        status = "Done" if completed[i] else "Pending"
        print(f"{i + 1}. {tasks[i]} - {status}")


tasks = []
completed = []

while True:
    show_menu()
    choice = input("Enter choice (1-5): ").strip()

    if choice == "1":                # ADD MULTIPLE TASKS
        while True:
            task = input("Enter task: ").strip()
            if task:
                tasks.append(task)
                completed.append(False)
                print("Task added.")
            else:
                print("Task cannot be empty.")

            more = input("Add another task? (y/n): ").strip().lower()
            if more != "y":
                break

    elif choice == "2":            #VIEW TASKS
        view_tasks(tasks, completed)

    elif choice == "3":            # MARK COMPLETED
        view_tasks(tasks, completed)
        try:
            num = int(input("Enter task number to mark completed: "))
            if 1 <= num <= len(tasks):
                completed[num - 1] = True
                print("Task marked as completed.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "4":             # DELETE TASK
        view_tasks(tasks, completed)
        try:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                completed.pop(num - 1)
                print(f"Deleted task: {removed}")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "5":              # EXIT
        print("Exiting To-Do List. Bye!")
        break

    else:
        print("Invalid choice. Please select 1–5.")
