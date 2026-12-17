# Fitness App. Первый спринт

На 17 декабря 2026 года закрыто 6 из 10 задач первого спринта. Объём завершённых задач — **26 из 39 SP**. В работе и очереди осталось 13 SP.

Это учебный срез. Закрытые задачи подтверждаются [историей Issues](https://github.com/Barzabel/fitness-app-backlog/issues?q=is%3Aissue+is%3Aclosed+milestone%3A%22Sprint+1%3A+MVP%22). Распределение открытых задач между этапами отражает план на момент разбора. Ссылки в таблице ведут к исходным требованиям.

## Kanban

| Todo (11) | In Progress (2 из 2) | Review (1) | Done (6) |
| --- | --- | --- | --- |
| [#13 Профиль](https://github.com/Barzabel/fitness-app-backlog/issues/13) | [#9 Недельная цель](https://github.com/Barzabel/fitness-app-backlog/issues/9) | [#19 Модуль авторизации](https://github.com/Barzabel/fitness-app-backlog/issues/19) | [#1 Регистрация](https://github.com/Barzabel/fitness-app-backlog/issues/1) |
| [#3 Восстановление пароля](https://github.com/Barzabel/fitness-app-backlog/issues/3) | [#7 Удаление записи](https://github.com/Barzabel/fitness-app-backlog/issues/7) |  | [#16 Сборка и тесты](https://github.com/Barzabel/fitness-app-backlog/issues/16) |
| [#6 Правка занятия](https://github.com/Barzabel/fitness-app-backlog/issues/6) |  |  | [#2 Вход по email](https://github.com/Barzabel/fitness-app-backlog/issues/2) |
| [#10 Отчёт за месяц](https://github.com/Barzabel/fitness-app-backlog/issues/10) |  |  | [#4 Запись занятия](https://github.com/Barzabel/fitness-app-backlog/issues/4) |
| [#17 Описание API](https://github.com/Barzabel/fitness-app-backlog/issues/17) |  |  | [#5 История занятий](https://github.com/Barzabel/fitness-app-backlog/issues/5) |
| [#11 Экспорт CSV](https://github.com/Barzabel/fitness-app-backlog/issues/11) |  |  | [#18 Пустая статистика](https://github.com/Barzabel/fitness-app-backlog/issues/18) |
| [#14 Смена пароля](https://github.com/Barzabel/fitness-app-backlog/issues/14) |  |  |  |
| [#8 Фотография](https://github.com/Barzabel/fitness-app-backlog/issues/8) |  |  |  |
| [#12 Напоминания](https://github.com/Barzabel/fitness-app-backlog/issues/12) |  |  |  |
| [#15 Удаление аккаунта](https://github.com/Barzabel/fitness-app-backlog/issues/15) |  |  |  |
| [#20 Тёмная тема](https://github.com/Barzabel/fitness-app-backlog/issues/20) |  |  |  |

Пока две задачи находятся в работе, следующую не начинаем. После проверки модуля авторизации и освобождения места в работу можно взять профиль. Остальные задачи в очереди относятся к следующим спринтам.

## Roadmap

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %d.%m
    tickInterval 1week
    todayMarker off
    section Sprint 1
    MVP, 39 SP             :s1, 2026-12-17, 2026-12-31
    section Sprint 2
    Аналитика, 22 SP       :s2, 2026-12-31, 2027-01-14
    section Sprint 3
    Полировка, 21 SP       :s3, 2027-01-14, 2027-01-28
```

| Спринт | Срок | Задачи | SP |
| --- | --- | --- | ---: |
| [1. MVP](https://github.com/Barzabel/fitness-app-backlog/milestone/1) | 31.12.2026 | [#1](https://github.com/Barzabel/fitness-app-backlog/issues/1) [#2](https://github.com/Barzabel/fitness-app-backlog/issues/2) [#4](https://github.com/Barzabel/fitness-app-backlog/issues/4) [#5](https://github.com/Barzabel/fitness-app-backlog/issues/5) [#7](https://github.com/Barzabel/fitness-app-backlog/issues/7) [#9](https://github.com/Barzabel/fitness-app-backlog/issues/9) [#13](https://github.com/Barzabel/fitness-app-backlog/issues/13) [#16](https://github.com/Barzabel/fitness-app-backlog/issues/16) [#18](https://github.com/Barzabel/fitness-app-backlog/issues/18) [#19](https://github.com/Barzabel/fitness-app-backlog/issues/19) | 39 |
| [2. Аналитика](https://github.com/Barzabel/fitness-app-backlog/milestone/2) | 14.01.2027 | [#3](https://github.com/Barzabel/fitness-app-backlog/issues/3) [#6](https://github.com/Barzabel/fitness-app-backlog/issues/6) [#10](https://github.com/Barzabel/fitness-app-backlog/issues/10) [#11](https://github.com/Barzabel/fitness-app-backlog/issues/11) [#14](https://github.com/Barzabel/fitness-app-backlog/issues/14) [#17](https://github.com/Barzabel/fitness-app-backlog/issues/17) | 22 |
| [3. Полировка](https://github.com/Barzabel/fitness-app-backlog/milestone/3) | 28.01.2027 | [#8](https://github.com/Barzabel/fitness-app-backlog/issues/8) [#12](https://github.com/Barzabel/fitness-app-backlog/issues/12) [#15](https://github.com/Barzabel/fitness-app-backlog/issues/15) [#20](https://github.com/Barzabel/fitness-app-backlog/issues/20) | 21 |

## Story Points

Сортировка по убыванию оценки. При одинаковых оценках первыми стоят задачи с меньшим номером.

| Issue | Название | Priority | Story Points | Sprint |
| --- | --- | --- | ---: | --- |
| [#4](https://github.com/Barzabel/fitness-app-backlog/issues/4) | Запись новой тренировки | High | 8 | Sprint 1 |
| [#15](https://github.com/Barzabel/fitness-app-backlog/issues/15) | Удаление аккаунта | Low | 8 | Sprint 3 |
| [#1](https://github.com/Barzabel/fitness-app-backlog/issues/1) | Регистрация по email | High | 5 | Sprint 1 |
| [#3](https://github.com/Barzabel/fitness-app-backlog/issues/3) | Восстановление пароля | Medium | 5 | Sprint 2 |
| [#5](https://github.com/Barzabel/fitness-app-backlog/issues/5) | Просмотр истории тренировок | High | 5 | Sprint 1 |
| [#8](https://github.com/Barzabel/fitness-app-backlog/issues/8) | Добавление фото к тренировке | Low | 5 | Sprint 3 |
| [#9](https://github.com/Barzabel/fitness-app-backlog/issues/9) | Постановка цели по количеству тренировок | High | 5 | Sprint 1 |
| [#10](https://github.com/Barzabel/fitness-app-backlog/issues/10) | Просмотр статистики за месяц | Medium | 5 | Sprint 2 |
| [#12](https://github.com/Barzabel/fitness-app-backlog/issues/12) | Напоминания о тренировках | Low | 5 | Sprint 3 |
| [#2](https://github.com/Barzabel/fitness-app-backlog/issues/2) | Вход по email и паролю | High | 3 | Sprint 1 |
| [#6](https://github.com/Barzabel/fitness-app-backlog/issues/6) | Редактирование тренировки | Medium | 3 | Sprint 2 |
| [#11](https://github.com/Barzabel/fitness-app-backlog/issues/11) | Экспорт данных в CSV | Low | 3 | Sprint 2 |
| [#13](https://github.com/Barzabel/fitness-app-backlog/issues/13) | Редактирование профиля | Medium | 3 | Sprint 1 |
| [#14](https://github.com/Barzabel/fitness-app-backlog/issues/14) | Смена пароля | Low | 3 | Sprint 2 |
| [#16](https://github.com/Barzabel/fitness-app-backlog/issues/16) | Настроить CI/CD через GitHub Actions | High | 3 | Sprint 1 |
| [#17](https://github.com/Barzabel/fitness-app-backlog/issues/17) | Написать API-документацию | Medium | 3 | Sprint 2 |
| [#19](https://github.com/Barzabel/fitness-app-backlog/issues/19) | Вынести логику авторизации в отдельный модуль | Low | 3 | Sprint 1 |
| [#20](https://github.com/Barzabel/fitness-app-backlog/issues/20) | Тёмная тема приложения | Low | 3 | Sprint 3 |
| [#7](https://github.com/Barzabel/fitness-app-backlog/issues/7) | Удаление тренировки | Medium | 2 | Sprint 1 |
| [#18](https://github.com/Barzabel/fitness-app-backlog/issues/18) | Ошибка при делении на ноль в статистике | High | 2 | Sprint 1 |

## Burndown

Время закрытия взято из поля `closed_at` GitHub и переведено в московское. Все шесть событий относятся к 17.12.2026.

| Время, МСК | Задача | Снято, SP | Остаток, SP |
| --- | --- | ---: | ---: |
| Старт | Объём первого спринта | 0 | 39 |
| 17:10:13 | [#1 Регистрация](https://github.com/Barzabel/fitness-app-backlog/issues/1) | 5 | 34 |
| 17:11:18 | [#16 Сборка и тесты](https://github.com/Barzabel/fitness-app-backlog/issues/16) | 3 | 31 |
| 17:11:21 | [#2 Вход по email](https://github.com/Barzabel/fitness-app-backlog/issues/2) | 3 | 28 |
| 17:11:25 | [#4 Запись занятия](https://github.com/Barzabel/fitness-app-backlog/issues/4) | 8 | 20 |
| 17:11:29 | [#5 История занятий](https://github.com/Barzabel/fitness-app-backlog/issues/5) | 5 | 15 |
| 17:11:33 | [#18 Пустая статистика](https://github.com/Barzabel/fitness-app-backlog/issues/18) | 2 | 13 |

Для [задачи № 1](https://github.com/Barzabel/fitness-app-backlog/issues/1) есть [слитый PR № 21](https://github.com/Barzabel/fitness-app-backlog/pull/21), для [задачи № 16](https://github.com/Barzabel/fitness-app-backlog/issues/16) — [успешная сборка](https://github.com/Barzabel/fitness-app-backlog/actions/runs/50072193046). Закрытия № 2, 4, 5 и 18 смоделированы для расчёта Velocity. Это один учебный цикл. Для прогноза скорости команды нужны наблюдения за несколькими сопоставимыми спринтами.
