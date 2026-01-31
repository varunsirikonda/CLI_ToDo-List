# A simple ToDo list application
print("Hi, Welcome to ToDo List Application")
print("------------------")
print("Let's Get Started...")

tasks = []
# Main loop
while True:
    # Display menu
    print("\nMenu:")
    print("1. Add Task")
    print("2. View Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")
    # Handle user choices
    if choice == '1':
        task = input("Enter Task: ")
        #change the path accordingly
        with open("E:/CLI_projects/CLI_to-do-list/tasks.txt", "a") as file:
            file.write(task + "\n")
        print("Task added!")

    elif choice == '2':
        try:
            #change the path accordingly
            with open("E:/CLI_projects/CLI_to-do-list/tasks.txt", "r") as file:
             tasks = file.readlines()
            if not tasks:
                print("No tasks yet!..")
            else:
                print("Your Tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task.strip()}")

        except FileNotFoundError:
            print("No tasks yet!..")

    elif choice == "3":
        try:
            #change the path accordingly
            with open("E:/CLI_projects/CLI_to-do-list/tasks.txt", "r") as file:
                tasks = file.readlines()
            if not tasks:
                print("No tasks to delete!..")
            else:
                print("Your Tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task.strip()}")
                task_num = int(input("Enter task number to delete: "))
                if 1 <= task_num <= len(tasks):
                    tasks.pop(task_num - 1)
                    with open("E:/CLI_projects/CLI_to-do-list/tasks.txt", "w") as file:
                        file.writelines(tasks)
                    print("Task deleted!")
                else:
                    print("Invalid task number.")

        except FileNotFoundError:
            print("No tasks to delete!..")  

    elif choice == '4':
        print("Exiting... Goodbye!")
        break