tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})
        print("Task added!")

    elif choice == "2":
        for i, task in enumerate(tasks, 1):
            status = "Completed" if task["done"] else "Pending"
            print(i, task["task"], "-", status)

    elif choice == "3":
        num = int(input("Enter task number: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("Task completed!")

    elif choice == "4":
        num = int(input("Enter task number: "))
        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")