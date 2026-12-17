import sqlite3
from contextlib import closing
from hashlib import scrypt

import pytest

from src.auth import current_user, register, setup


@pytest.fixture
def db():
    with closing(sqlite3.connect(":memory:")) as conn:
        setup(conn)
        yield conn


def test_success_creates_session_and_sends_one_email(db):
    mail = []
    session = register(
        db, " USER+1@Example.org ", "ёжик1234", "ёжик1234", send=mail.append
    )
    assert session.email == "user+1@example.org"
    assert current_user(db, session.token) == session.email
    assert current_user(db, "unrelated") is None
    assert len(mail) == 1
    assert str(mail[0]["To"]) == session.email
    assert "Добро пожаловать" in str(mail[0]["Subject"])
    assert "ёжик1234" not in mail[0].get_content()
    assert session.token not in repr(session)


@pytest.mark.parametrize(
    "email",
    [
        "",
        "invalid",
        "user@",
        "@example.org",
        "a@a",
        "u@a..org",
        "u..x@e.org",
        "u@-domain.org",
        "two@@example.org",
        "a b@e.org",
        "a@b.1",
        "x" * 65 + "@e.org",
        "x@" + "x" * 64 + ".org",
        "u@" + "long." * 52 + "org",
        "u@e.org\nBcc: s@example.org",
    ],
)
def test_invalid_email_has_no_side_effects(db, email):
    mail = []
    with pytest.raises(ValueError, match="Некорректный email"):
        register(db, email, "abcdefgh", "abcdefgh", send=mail.append)
    assert db.execute("SELECT count(*) FROM accounts").fetchone() == (0,)
    assert not mail


@pytest.mark.parametrize(
    "password,confirmation,error",
    [("1234567", "1234567", "8 символов"), ("12345678", "12345679", "не совпадают")],
)
def test_invalid_password(db, password, confirmation, error):
    mail = []
    with pytest.raises(ValueError, match=error):
        register(db, "u@example.org", password, confirmation, send=mail.append)
    assert db.execute("SELECT count(*) FROM accounts").fetchone() == (0,)
    assert not mail


def test_duplicate_keeps_original_account_and_mailbox(db):
    mail = []
    first = register(db, "a@example.org", "abcdefgh", "abcdefgh", send=mail.append)
    with pytest.raises(ValueError, match="уже зарегистрирован"):
        register(db, "A@example.org", "new-password", "new-password", send=mail.append)
    assert len(mail) == 1
    assert current_user(db, first.token) == "a@example.org"
    assert db.execute("SELECT count(*) FROM accounts").fetchone() == (1,)


def test_secret_storage(db):
    sessions = [
        register(db, address, "abcdefgh", "abcdefgh", send=lambda msg: None)
        for address in ("a@example.org", "b@example.org")
    ]
    a, b = db.execute(
        "SELECT salt, password_hash, session_hash FROM accounts ORDER BY email"
    ).fetchall()
    assert a[0] != b[0] and a[1] != b[1]
    assert a[1] == scrypt(
        b"abcdefgh", salt=a[0], n=2**15, r=8, p=3, maxmem=64 << 20, dklen=32
    )
    assert a[2] != sessions[0].token.encode()
    assert sessions[0].token != sessions[1].token


def test_mail_error_rolls_back_registration(db):
    def offline(message):
        raise OSError("offline")

    with pytest.raises(OSError, match="offline"):
        register(db, "test@example.org", "abcdefgh", "abcdefgh", send=offline)
    assert db.execute("SELECT count(*) FROM accounts").fetchone() == (0,)
    mail = []
    register(db, "test@example.org", "abcdefgh", "abcdefgh", send=mail.append)
    assert len(mail) == 1
