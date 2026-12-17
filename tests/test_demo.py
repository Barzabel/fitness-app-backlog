import pytest

from src import demo


@pytest.mark.parametrize(
    "confirm,code,fragment",
    [("abcdefgh", 0, "Добро пожаловать"), ("different", 1, "не совпадают")],
)
def test_demo(monkeypatch, capsys, confirm, code, fragment):
    passwords = iter(["abcdefgh", confirm])
    monkeypatch.setattr("builtins.input", lambda prompt: "demo@example.org")
    monkeypatch.setattr(demo, "getpass", lambda prompt: next(passwords))
    assert demo.main() == code
    text = capsys.readouterr().out
    assert fragment in text
    assert "abcdefgh" not in text
