import pytest

import todo


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(todo, "DB", tmp_path / "tasks.json")


def titles():
    return [t["title"] for t in todo.load()]


def test_add_done_clear():
    todo.main(["add", "first"])
    todo.main(["add", "second"])
    todo.main(["done", "1"])
    todo.main(["clear"])
    tasks = todo.load()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "second" and not tasks[0]["done"]


def test_undone():
    todo.main(["add", "a"])
    todo.main(["done", "1"])
    todo.main(["undone", "1"])
    assert not todo.load()[0]["done"]


def test_edit_and_remove():
    todo.main(["add", "old", "name"])
    todo.main(["edit", "1", "new", "name"])
    assert titles() == ["new name"]
    todo.main(["remove", "1"])
    assert titles() == []


def test_priority():
    todo.main(["add", "a"])
    todo.main(["priority", "1", "HIGH"])
    assert todo.load()[0]["priority"] == "high"
    with pytest.raises(SystemExit):
        todo.main(["priority", "1", "urgent"])


def test_invalid_task_number():
    todo.main(["add", "a"])
    with pytest.raises(SystemExit):
        todo.main(["done", "5"])
    with pytest.raises(SystemExit):
        todo.main(["done", "abc"])


def test_search_and_stats(capsys):
    todo.main(["add", "Buy milk"])
    todo.main(["add", "Call mom"])
    todo.main(["done", "2"])
    capsys.readouterr()
    todo.main(["search", "MILK"])
    assert "Buy milk" in capsys.readouterr().out
    todo.main(["stats"])
    assert "1/2 tasks done (50%)" in capsys.readouterr().out
