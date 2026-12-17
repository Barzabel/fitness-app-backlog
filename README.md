# Fitness App Backlog

[Все 20 задач](https://github.com/Barzabel/fitness-app-backlog/issues?q=is%3Aissue+sort%3Acreated-asc) · [Спринты](https://github.com/Barzabel/fitness-app-backlog/milestones) · [Проверки](https://github.com/Barzabel/fitness-app-backlog/actions)

Учебный бэклог мобильного дневника тренировок. За три спринта нужно связать регистрацию с записью занятий, недельной целью и статистикой. На примере [задачи № 1](https://github.com/Barzabel/fitness-app-backlog/issues/1) можно проследить путь от пользовательской истории до проверенного кода.

[Срез первого спринта](docs/sprint.md) · [Дорожная карта](docs/sprint.md#roadmap) · [Оценки по убыванию](docs/sprint.md#story-points) · [Остаток работ](docs/sprint.md#burndown)

## План работ

| Спринт | Задач | Story Points | Срок |
| --- | ---: | ---: | --- |
| [MVP](https://github.com/Barzabel/fitness-app-backlog/milestone/1) | 10 | 39 | 31.12.2026 |
| [Аналитика](https://github.com/Barzabel/fitness-app-backlog/milestone/2) | 6 | 22 | 14.01.2027 |
| [Полировка](https://github.com/Barzabel/fitness-app-backlog/milestone/3) | 4 | 21 | 28.01.2027 |
| **Итого** | **20** | **82** | |

[Назначение продукта](docs/vision.md) · [Порядок выполнения задач и оценки](docs/backlog.md) · [Критерии готовности](docs/definition-of-done.md)

Проект демонстрирует ведение бэклога. Часть закрытий первого спринта используется для учебного расчёта Velocity. Такие задачи отмечены в комментариях. Реализованный пример позволяет запустить консольную регистрацию и проверить поведение функции на тестовых данных.

## Регистрация по email

Нужен Python 3.11. После клонирования репозитория откройте его корневую папку. Для запуска формы достаточно стандартной библиотеки.

```sh
python -m src.demo
```

Укажите вымышленный адрес `runner@example.org` и дважды введите тестовый пароль длиной от восьми символов. Форма скрывает ввод пароля. После регистрации появятся адрес текущего пользователя и тема приветственного письма. Для проверки ошибки введите разные пароли.

Форма использует временную базу SQLite и локальный почтовый ящик. При выходе данные исчезают. Программа не отправляет письма в интернет. В тестах можно вызвать `register()` несколько раз для одной базы, проверить уникальность адреса и передать функцию доставки, которая имитирует сбой.

## Как запустить проверки

В активированном виртуальном окружении выполните команды из корня проекта.

```sh
python -m pip install -r requirements.txt
python -m pytest tests/test_auth.py -q
python -m coverage run --branch --source=src -m pytest -q
python -m coverage report --show-missing --fail-under=80
ruff check src tests
ruff format --check src tests
```

Для [Pull Request](.github/pull_request_template.md) и каждого изменения основной ветки [Registration CI](.github/workflows/ci.yml) проверяет код и собирает архив примера с отчётом о покрытии.

## Как добавить задачу

1. Заполните [шаблон пользовательской истории](.github/ISSUE_TEMPLATE/user-story.md). Укажите наблюдаемый результат для обычного ввода, границы диапазона и ошибки.
2. Выберите тип, приоритет и спринт. При создании задачи [автоматически добавляется triage](.github/workflows/auto-label.yml). После проверки описания эту метку можно снять. Метка bug [назначает владельца репозитория](.github/workflows/assign-bug.yml).
3. В описании изменения укажите номер задачи. Например, `Closes #1` закроет её при слиянии в main. Если нужно только показать связь, используйте `Refs #1`.

Лицензия [MIT](LICENSE).
