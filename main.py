import os
import json

FILE_NAME = 'tasks.json'

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return [],1
    with open(FILE_NAME,"r") as file:
        tasks = json.load(file)

    if len(tasks) == 0:
        return tasks,1
    max_id = max(task["id"] for task in tasks)
    return tasks,max_id + 1

tasks,next_id = load_tasks()

def save_tasks(tasks):
    with open(FILE_NAME,"w") as file:
        json.dump(tasks,file,indent=4)



def show_menu():
    print("========TASK MANAGER ==========")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Mark Task Complete")
    print("4. Delete Task")
    print("5. Exit")


def add_task(next_id):
    task_title = input("Enter task: ").strip()
    if task_title == "":
        print("Task Title cannot be empty.")
        return next_id
    for task in tasks:
        if task["title"].lower() == task_title.lower():
            print("Task already exists.")
            return next_id
        
    task = {"id": next_id, "title": task_title, "completed": False}
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")
    return next_id+1


def show_tasks():
    if len(tasks) == 0:
        print("No tasks found")
    else:
        print("\n-- Current Tasks ---")
        for task in tasks:
            status = "Complete" if task["completed"] else "Pending"
            print(f"id : {task['id']}  | title : {task['title']} | status : {status}")


def mark_task_complete():
    if len(tasks) == 0:
        print("No tasks available to mark task complete")
        return
    try:
        task_id = int(input("Enter task id to mark complete: "))
    except ValueError:
        print("Error: please enter a valid numerical value")
        return
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print(f"Task {task['title']} marked complete successfully.")
            break
    else:
        print(f"No tasks found with ID {task_id}")


def delete_task():
    if len(tasks) == 0:
        print("No tasks available to delete.")
        return
    try:
        task_id = int(input("Enter task id to delete task: "))
    except ValueError:
        print("Error: Please enter a valid numerical ID")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print(f"Task {task['title']} removed successfully. ")
            break

    else:
        print(f"No tasks found with ID {task_id}")


while True:
    show_menu()

    choice = input("Choose an option: ").strip()
    # print("You selected: ",choice)
    if choice == "1":
        next_id = add_task(next_id)

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        mark_task_complete()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("Command line task manager exited successfully. Goodbye!")
        break
    else:
        print("Invalid choice. select options 1-5 from the menu only")
