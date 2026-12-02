# Simple To-Do CLI

![Tests](https://github.com/Atefeh97hmt/simple-todo-cli/actions/workflows/tests.yml/badge.svg)

A tiny command-line to-do list written in Python (no dependencies).

## Usage

```bash
python todo.py help    # list all commands
python todo.py add Buy milk
python todo.py list
python todo.py done 1
python todo.py undone 1
python todo.py edit 1 Buy oat milk
python todo.py priority 1 high
python todo.py remove 1
python todo.py clear   # remove finished tasks
python todo.py stats   # show progress
python todo.py search milk
```

Tasks are stored in `tasks.json` next to the script.
To store them somewhere else, set `TODO_FILE`:

```bash
export TODO_FILE=~/my-tasks.json
```

## Tests

```bash
pip install pytest
pytest
```
