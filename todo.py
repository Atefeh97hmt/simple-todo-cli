#!/usr/bin/env python3
"""A tiny command-line to-do list. Tasks are saved in tasks.json."""
import json
import os
import sys
from datetime import date
from pathlib import Path

# Set TODO_FILE to keep your tasks somewhere else, e.g. TODO_FILE=~/tasks.json
DB = Path(os.environ.get("TODO_FILE", Path(__file__).with_name("tasks.json"))).expanduser()

__version__ = "1.1.0"

USAGE = "Usage: python todo.py [list | add <task> | done <n> | undone <n> | edit <n> <text> | priority <n> <low|medium|high> | remove <n> | clear | stats | search <text> | help | version]"


def load():
    return json.loads(DB.read_text()) if DB.exists() else []


def save(tasks):
    DB.write_text(json.dumps(tasks, indent=2, ensure_ascii=False))


PRIORITIES = ["low", "medium", "high"]
PRIORITY_MARK = {"low": "", "medium": " (!)", "high": " (!!!)"}


# Colors only when printing to a real terminal (not when piped to a file).
USE_COLOR = sys.stdout.isatty()
GRAY, RED, RESET = "\033[90m", "\033[31m", "\033[0m"


def color(text, code):
    return f"{code}{text}{RESET}" if USE_COLOR else text


def format_task(n, t):
    mark = PRIORITY_MARK[t.get("priority", "low")]
    added = f"  (added {t['added']})" if "added" in t else ""
    line = f"{n}. [{'x' if t['done'] else ' '}] {t['title']}{mark}{added}"
    if t["done"]:
        return color(line, GRAY)
    if t.get("priority") == "high":
        return color(line, RED)
    return line


def get_index(tasks, arg):
    """Turn a 1-based task number from the user into a list index."""
    try:
        i = int(arg) - 1
    except ValueError:
        raise SystemExit(f"Error: '{arg}' is not a number.")
    if not 0 <= i < len(tasks):
        raise SystemExit(f"Error: there is no task {arg}.")
    return i


def cmd_add(tasks, args):
    tasks.append({"title": " ".join(args), "done": False, "added": date.today().isoformat()})
    save(tasks)
    print("Added.")


def cmd_done(tasks, args):
    tasks[get_index(tasks, args[0])]["done"] = True
    save(tasks)
    print("Marked as done.")


def cmd_undone(tasks, args):
    tasks[get_index(tasks, args[0])]["done"] = False
    save(tasks)
    print("Marked as not done.")


def cmd_edit(tasks, args):
    tasks[get_index(tasks, args[0])]["title"] = " ".join(args[1:])
    save(tasks)
    print("Updated.")


def cmd_priority(tasks, args):
    level = args[1].lower()
    if level not in PRIORITIES:
        raise SystemExit(f"Error: priority must be one of {', '.join(PRIORITIES)}.")
    tasks[get_index(tasks, args[0])]["priority"] = level
    save(tasks)
    print(f"Priority set to {level}.")


def cmd_remove(tasks, args):
    removed = tasks.pop(get_index(tasks, args[0]))
    save(tasks)
    print(f"Removed: {removed['title']}")


def cmd_clear(tasks, args):
    save([t for t in tasks if not t["done"]])
    print("Removed finished tasks.")


def cmd_list(tasks, args):
    if not tasks:
        print("No tasks yet.")
    for n, t in enumerate(tasks, 1):
        print(format_task(n, t))


def cmd_search(tasks, args):
    word = " ".join(args).lower()
    found = [(n, t) for n, t in enumerate(tasks, 1) if word in t["title"].lower()]
    if not found:
        print("No matching tasks.")
    for n, t in found:
        print(format_task(n, t))


def cmd_stats(tasks, args):
    done = sum(t["done"] for t in tasks)
    total = len(tasks)
    percent = round(100 * done / total) if total else 0
    print(f"{done}/{total} tasks done ({percent}%)")


HELP = """Commands:
  list                       show all tasks (default)
  add <task>                 add a new task
  done <n> / undone <n>      mark task n as done / not done
  edit <n> <text>            rename task n
  priority <n> <level>       set priority: low, medium or high
  remove <n>                 delete task n
  clear                      delete all finished tasks
  search <text>              find tasks containing text
  stats                      show how many tasks are done
  help                       show this message
  version                    show the version number"""


def cmd_help(tasks, args):
    print(HELP)


def cmd_version(tasks, args):
    print(f"todo {__version__}")


# command name -> (function, minimum number of arguments)
COMMANDS = {
    "add": (cmd_add, 1),
    "done": (cmd_done, 1),
    "undone": (cmd_undone, 1),
    "edit": (cmd_edit, 2),
    "priority": (cmd_priority, 2),
    "remove": (cmd_remove, 1),
    "clear": (cmd_clear, 0),
    "list": (cmd_list, 0),
    "stats": (cmd_stats, 0),
    "search": (cmd_search, 1),
    "help": (cmd_help, 0),
    "version": (cmd_version, 0),
}


def main(argv):
    cmd, args = (argv[0], argv[1:]) if argv else ("list", [])
    if cmd not in COMMANDS or len(args) < COMMANDS[cmd][1]:
        print(USAGE)
        print("Run 'python todo.py help' for details.")
        return
    COMMANDS[cmd][0](load(), args)


if __name__ == "__main__":
    main(sys.argv[1:])
