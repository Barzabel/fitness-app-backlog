"""Email registration for a classroom demonstration. No external mail is sent."""

import re
import secrets
import sqlite3
from collections.abc import Callable
from dataclasses import dataclass, field
from email.message import EmailMessage
from hashlib import scrypt, sha256

_LOCAL = re.compile(r"[a-z0-9!#$%&'*+/=?^_{}|~-]+(?:\.[a-z0-9!#$%&'*+/=?^_{}|~-]+)*")
_LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")


@dataclass(frozen=True)
class Session:
    email: str
    token: str = field(repr=False)


def setup(db: sqlite3.Connection) -> None:
    db.execute(
        """CREATE TABLE IF NOT EXISTS accounts (
            email TEXT PRIMARY KEY, salt BLOB NOT NULL, password_hash BLOB NOT NULL,
            session_hash BLOB NOT NULL
        )"""
    )


def normalize_email(value: str) -> str:
    """Accept ordinary ASCII addresses, with a case-insensitive account name."""
    value = value.strip().lower()
    local, _, domain = value.partition("@")
    labels = domain.split(".")
    if (
        len(value) > 254
        or len(local) > 64
        or not _LOCAL.fullmatch(local)
        or len(labels) < 2
        or any(not _LABEL.fullmatch(part) for part in labels)
        or not re.fullmatch("[a-z]{2,63}", labels[-1])
    ):
        raise ValueError("Некорректный email")
    return value


def register(
    db: sqlite3.Connection,
    email: str,
    password: str,
    confirmation: str,
    *,
    send: Callable[[EmailMessage], None],
) -> Session:
    """Register on a dedicated connection and hand off a welcome email."""
    address = normalize_email(email)
    if len(password) < 8:
        raise ValueError("Пароль должен содержать не менее 8 символов")
    if password != confirmation:
        raise ValueError("Пароли не совпадают")

    salt = secrets.token_bytes(16)
    digest = scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**15,
        r=8,
        p=3,
        maxmem=64 << 20,
        dklen=32,
    )
    session = Session(email=address, token=secrets.token_urlsafe(32))
    token_hash = sha256(session.token.encode()).digest()
    message = EmailMessage()
    message["To"] = address
    message["From"] = "Fitness App <welcome@example.org>"
    message["Subject"] = "Добро пожаловать в Fitness App"
    message.set_content(
        "Аккаунт создан. Запишите первую тренировку и задайте цель на неделю."
    )

    # The unique index handles concurrent attempts for the same address.
    with db:
        try:
            db.execute(
                "INSERT INTO accounts VALUES (?, ?, ?, ?)",
                (address, salt, digest, token_hash),
            )
        except sqlite3.IntegrityError as exc:
            raise ValueError("Этот email уже зарегистрирован") from exc
        send(message)
    return session


def current_user(db: sqlite3.Connection, token: str) -> str | None:
    digest = sha256(token.encode()).digest()
    row = db.execute(
        "SELECT email FROM accounts WHERE session_hash = ?", (digest,)
    ).fetchone()
    return row[0] if row else None
