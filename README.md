# Task Tracker CLI

A simple command-line tool to add, update, delete, and track tasks.
Built with pure Python (only the standard library — no external
packages needed). Tasks are stored in a `tasks.json` file, which is
created automatically the first time you add a task.

Project based on: https://roadmap.sh/projects/task-tracker

## Requirements

- Python 3.7 or higher

## How to Run

Run the script with `python3`, followed by a command and its arguments.

```bash
python3 task_cli.py <command> [arguments]
```

## Commands

### Add a task

```bash
python3 task_cli.py add "Buy groceries"
```
Output: `Task added successfully (ID: 1)`

### List tasks

```bash
python3 task_cli.py list                # all tasks
python3 task_cli.py list todo           # only "todo" tasks
python3 task_cli.py list in-progress    # only "in-progress" tasks
python3 task_cli.py list done           # only "done" tasks
```

### Update a task's description

```bash
python3 task_cli.py update 1 "Buy groceries and cook dinner"
```

### Delete a task

```bash
python3 task_cli.py delete 1
```

### Change a task's status

```bash
python3 task_cli.py mark-in-progress 1
python3 task_cli.py mark-done 1
```

## Task Fields

Each task saved in `tasks.json` has:

| Field         | Meaning                                   |
|---------------|--------------------------------------------|
| `id`          | Unique number for the task                |
| `description` | What the task is                          |
| `status`      | `todo`, `in-progress`, or `done`          |
| `createdAt`   | When the task was created                 |
| `updatedAt`   | When the task was last changed            |

## Error Handling

The CLI shows a clear error message (instead of crashing) when:
- A command is missing required arguments (e.g. `add` with no description)
- A task ID isn't a valid number
- A task ID doesn't exist
- An invalid status is passed to `list`
- An unknown command is used

## Example

```bash
$ python3 task_cli.py add "Buy groceries"
Task added successfully (ID: 1)

$ python3 task_cli.py add "Read a book"
Task added successfully (ID: 2)

$ python3 task_cli.py mark-in-progress 2
Task 2 marked as in-progress

$ python3 task_cli.py list
[1] (todo) Buy groceries
[2] (in-progress) Read a book

$ python3 task_cli.py list in-progress
[2] (in-progress) Read a book
```