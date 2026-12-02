import todo


def test_add_done_clear(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(todo, "DB", tmp_path / "tasks.json")
    todo.main(["add", "first"])
    todo.main(["add", "second"])
    todo.main(["done", "1"])
    todo.main(["clear"])
    tasks = todo.load()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "second" and not tasks[0]["done"]
