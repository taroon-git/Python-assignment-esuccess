import json
import os


TASKS_FILE = "tasks.json"

## Load tasks from JSON file

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as file:
        return json.load(file)
    

## save tasks in json file

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


## Add tasks

def add_task():
    description = input("Etner task description:")
    tasks = load_tasks()

    ## Generate unique ID
    new_id = 1 if not tasks else tasks[-1]["id"] + 1
    new_task = {
        "id": new_id, 
        "description": description,
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)


def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.\n")
        return
    
    print("Your tasks------")

    for task in tasks:
        status = "completed" if task["completed"] else "Not completed"
        print(f"ID:{task['id']} | {task['description']} | {status}")

def completed_task():
    task_id = int(input("Enter task ID to mark completed"))

    tasks = load_tasks()
    found = False

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            found = True
            break

    if found:
        save_tasks(tasks)
        print("Tasks marked as completed!")
    else:
        print("Task ID not found")

## delete tasks

def delete_task():
    task_id = int(input("Enter task Id"))
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(tasks) == len(new_tasks):
        print("Task id not found")
    else:
        save_tasks(new_tasks)
        print("Task deleted successfully!")


## Main function


def main():
    while True:

        print("To do list manager")
        print("-----------------------")

        print("1. Add Tasks")
        print("2. View Tasks")
        print("3. Complete Tasks")
        print("4. Delete Tasks")
        print("5. Exit")


        choice = input("Enter your choice: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            completed_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice;")

    
if __name__ == "__main__":
    main()
