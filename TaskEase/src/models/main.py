from task_manager import TaskManager

manager = TaskManager("tasks.csv")

while True:

    print("\n===== TaskEase =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Edit Task")
    print("4. Change Status")
    print("5. Remove Task")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "1":

        manager.list_tasks()

    elif choice == "2":

        title = input("Title: ")
        desc = input("Description: ")

        manager.add_task(
            title=title,
            description=desc
        )

        print("Task added.")

    elif choice == "3":

        task_id = int(input("Task ID: "))

        title = input("New title: ")
        desc = input("New description: ")

        manager.edit_task(
            task_id,
            title,
            desc
        )

        print("Task updated.")

    elif choice == "4":

        task_id = int(input("Task ID: "))

        print("todo")
        print("in_progress")
        print("done")

        status = input("Status: ")

        manager.update_status(
            task_id,
            status
        )

        print("Status updated.")

    elif choice == "5":

        task_id = int(input("Task ID: "))

        manager.remove_task(task_id)

        print("Task removed.")

    elif choice == "6":

        break

    else:

        print("Invalid choice")