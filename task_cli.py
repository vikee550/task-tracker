# ===== IMPORTS =====
# sys module gives us access to command line arguments
import sys
# json module lets us save/load Python data as a JSON file
import json
# datetime module lets us get the current date and time
from datetime import datetime


# ===== SETTINGS =====
# This variable holds the name of the file where tasks are stored
TASKS_FILE = "tasks.json"

# Valid status values we accept for the "list" filter
VALID_STATUSES = ("todo", "in-progress", "done")


# ===== HELPER FUNCTIONS =====

def load_tasks():
    """Reads all tasks from the file and returns them as a Python list."""
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        # If the file is corrupted/empty/invalid JSON, don't crash —
        # show the user a clear error instead
        print(f"Error: '{TASKS_FILE}' is corrupted or not valid JSON.")
        sys.exit(1)


def save_tasks(tasks):
    """Writes the full list of tasks back to the file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def parse_task_id(raw_id):
    """Converts text into a number (task ID). Shows an error if it's invalid."""
    try:
        return int(raw_id)
    except ValueError:
        print(f"Error: '{raw_id}' is not a valid task ID (must be a number).")
        sys.exit(1)


# ===== MAIN PROGRAM START =====

args = sys.argv[1:]

if len(args) == 0:
    print("Please provide a command, e.g. add, list, delete")
    sys.exit(1)

command = args[0]

# ===== ADD COMMAND =====
if command == "add":
    # Check whether a description was provided
    if len(args) < 2:
        print('Error: Please provide a description. Usage: task-cli add "description"')
        sys.exit(1)

    description = args[1].strip()

    # Check that the description isn't empty
    if description == "":
        print("Error: Task description cannot be empty.")
        sys.exit(1)

    tasks = load_tasks()
    timestamp = datetime.now().isoformat()

    new_task = {
        "id": len(tasks) + 1,
        "description": description,
        "status": "todo",
        "createdAt": timestamp,
        "updatedAt": timestamp
    }

    tasks.append(new_task)
    save_tasks(tasks)

    print(f"Task added successfully (ID: {new_task['id']})")

# ===== LIST COMMAND =====
elif command == "list":
    tasks = load_tasks()

    if len(args) > 1:
        status_filter = args[1]

        # Check whether the status filter is valid
        if status_filter not in VALID_STATUSES:
            print(f"Error: Invalid status '{status_filter}'. Valid options: todo, in-progress, done.")
            sys.exit(1)

        tasks = [task for task in tasks if task['status'] == status_filter]

    if len(tasks) == 0:
        print("No tasks found.")
    else:
        for task in tasks:
            print(f"[{task['id']}] ({task['status']}) {task['description']}")

# ===== UPDATE COMMAND =====
elif command == "update":
    # Check whether both the ID and description were provided
    if len(args) < 3:
        print('Error: Usage: task-cli update <id> "new description"')
        sys.exit(1)

    task_id = parse_task_id(args[1])
    new_description = args[2].strip()

    if new_description == "":
        print("Error: Task description cannot be empty.")
        sys.exit(1)

    tasks = load_tasks()
    found = False

    for task in tasks:
        if task['id'] == task_id:
            task['description'] = new_description
            task['updatedAt'] = datetime.now().isoformat()
            found = True

    if found:
        save_tasks(tasks)
        print(f"Task {task_id} updated successfully")
    else:
        print(f"Error: No task found with ID {task_id}")

# ===== DELETE COMMAND =====
elif command == "delete":
    if len(args) < 2:
        print("Error: Usage: task-cli delete <id>")
        sys.exit(1)

    task_id = parse_task_id(args[1])
    tasks = load_tasks()

    # List comprehension: build a new list containing only the tasks
    # whose ID does NOT match (i.e. the ones we are keeping)
    new_tasks = [task for task in tasks if task['id'] != task_id]

    # Check whether anything was actually removed (length changed)
    if len(new_tasks) == len(tasks):
        print(f"Error: No task found with ID {task_id}")
    else:
        save_tasks(new_tasks)
        print(f"Task {task_id} deleted successfully")

# ===== MARK-IN-PROGRESS COMMAND =====
elif command == "mark-in-progress":
    if len(args) < 2:
        print("Error: Usage: task-cli mark-in-progress <id>")
        sys.exit(1)

    task_id = parse_task_id(args[1])
    tasks = load_tasks()
    found = False

    for task in tasks:
        if task['id'] == task_id:
            # Set the status to "in-progress"
            task['status'] = "in-progress"
            task['updatedAt'] = datetime.now().isoformat()
            found = True

    if found:
        save_tasks(tasks)
        print(f"Task {task_id} marked as in-progress")
    else:
        print(f"Error: No task found with ID {task_id}")

# ===== MARK-DONE COMMAND =====
elif command == "mark-done":
    if len(args) < 2:
        print("Error: Usage: task-cli mark-done <id>")
        sys.exit(1)

    task_id = parse_task_id(args[1])
    tasks = load_tasks()
    found = False

    for task in tasks:
        if task['id'] == task_id:
            # Set the status to "done"
            task['status'] = "done"
            task['updatedAt'] = datetime.now().isoformat()
            found = True

    if found:
        save_tasks(tasks)
        print(f"Task {task_id} marked as done")
    else:
        print(f"Error: No task found with ID {task_id}")

# ===== IF THE COMMAND ISN'T RECOGNIZED =====
else:
    print(f"Error: Unknown command '{command}'.")
    print("Available commands: add, list, update, delete, mark-in-progress, mark-done")