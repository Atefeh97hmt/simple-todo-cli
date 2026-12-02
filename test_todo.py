import todo


def test_add_done_clear(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(todo, "DB", tmp_path / "tasks.json")
    todo.main(["add", "first"])
    todo.main(["add", "second"])
    todo.main(["done", "1"])
    todo.main(["clear"])
    assert todo.load() == [{"title": "second", "done": False}]
