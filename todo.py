tasks = []

def show_menu():
    print("\n--- To-Do List ---")
    print("1. View tasks")
    print("2. Add task")
    print("3. Delete task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        for i, task in enumerate(tasks):
            print(f"{i+1}. {task}")
    elif choice == "2":
        task = input("Enter new task: ")
        tasks.append(task)
        print("Task added!")
    elif choice == "3":
        num = int(input("Enter task number to delete: ")) - 1
        tasks.pop(num)
        print("Task deleted!")
    elif choice == "4":
        break
    else:
        print("Invalid choice!")
