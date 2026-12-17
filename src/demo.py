"""Console form that uses a disposable database and an in-memory mailbox."""

import sqlite3
from contextlib import closing
from getpass import getpass

from src.auth import current_user, register, setup


def main():
    mailbox = []
    with closing(sqlite3.connect(":memory:")) as db:
        setup(db)
        print("Учебная регистрация. Используйте вымышленные данные.")
        address = input("Email: ")
        password = getpass("Пароль: ")
        confirmation = getpass("Повторите пароль: ")
        try:
            session = register(db, address, password, confirmation, send=mailbox.append)
        except ValueError as exc:
            print(exc)
            return 1
        print("Текущий пользователь:", current_user(db, session.token))
        print("Локальная почта:", mailbox[0]["Subject"])
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
