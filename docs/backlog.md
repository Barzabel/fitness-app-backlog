# Задачи Fitness App

Запланировано 20 задач на три двухнедельных спринта. В таблицах приведён согласованный объём. Состояние работы можно проверить по номеру задачи или в [GitHub Issues](https://github.com/Barzabel/fitness-app-backlog/issues?q=is%3Aissue+sort%3Acreated-asc).

В каждом спринте сначала устраняем препятствия для основного сценария. В категории Must находятся обязательные задачи, в Should — важные дополнения, в Could — улучшения на случай свободного времени. В категорию Won’t для этого цикла попали платная подписка и интеграция с часами. Они за пределами этих 20 задач.

Story Points (SP) выражают относительную сложность с учётом рисков. Три балла соответствуют форме входа с известным сценарием, восемь — записи тренировки с проверкой ввода, хранением и разграничением доступа.

## [Sprint 1: MVP](https://github.com/Barzabel/fitness-app-backlog/milestone/1)

Регистрация открывает доступ к журналу. Без записи занятия нельзя проверить историю и недельную цель.

До 31.12.2026. Объём спринта — 39 SP.

| Задача | Название | Тип | Приоритет | MoSCoW | SP |
| --- | --- | --- | --- | --- | ---: |
| [#1](https://github.com/Barzabel/fitness-app-backlog/issues/1) | Регистрация по email | feature | High | Must | 5 |
| [#2](https://github.com/Barzabel/fitness-app-backlog/issues/2) | Вход по email и паролю | feature | High | Must | 3 |
| [#4](https://github.com/Barzabel/fitness-app-backlog/issues/4) | Запись новой тренировки | feature | High | Must | 8 |
| [#5](https://github.com/Barzabel/fitness-app-backlog/issues/5) | Просмотр истории тренировок | feature | High | Must | 5 |
| [#9](https://github.com/Barzabel/fitness-app-backlog/issues/9) | Постановка цели по количеству тренировок | feature | High | Must | 5 |
| [#16](https://github.com/Barzabel/fitness-app-backlog/issues/16) | Настроить CI/CD через GitHub Actions | test | High | Must | 3 |
| [#18](https://github.com/Barzabel/fitness-app-backlog/issues/18) | Ошибка при делении на ноль в статистике | bug | High | Must | 2 |
| [#7](https://github.com/Barzabel/fitness-app-backlog/issues/7) | Удаление тренировки | feature | Medium | Should | 2 |
| [#13](https://github.com/Barzabel/fitness-app-backlog/issues/13) | Редактирование профиля | feature | Medium | Should | 3 |
| [#19](https://github.com/Barzabel/fitness-app-backlog/issues/19) | Вынести логику авторизации в отдельный модуль | refactor | Low | Could | 3 |

## [Sprint 2: Аналитика](https://github.com/Barzabel/fitness-app-backlog/milestone/2)

После появления истории можно проверять расчёт статистики и сверять его с выгрузкой в CSV.

До 14.01.2027. Объём спринта — 22 SP.

| Задача | Название | Тип | Приоритет | MoSCoW | SP |
| --- | --- | --- | --- | --- | ---: |
| [#3](https://github.com/Barzabel/fitness-app-backlog/issues/3) | Восстановление пароля | feature | Medium | Should | 5 |
| [#6](https://github.com/Barzabel/fitness-app-backlog/issues/6) | Редактирование тренировки | feature | Medium | Should | 3 |
| [#10](https://github.com/Barzabel/fitness-app-backlog/issues/10) | Просмотр статистики за месяц | feature | Medium | Should | 5 |
| [#17](https://github.com/Barzabel/fitness-app-backlog/issues/17) | Написать API-документацию | docs | Medium | Should | 3 |
| [#11](https://github.com/Barzabel/fitness-app-backlog/issues/11) | Экспорт данных в CSV | feature | Low | Could | 3 |
| [#14](https://github.com/Barzabel/fitness-app-backlog/issues/14) | Смена пароля | feature | Low | Could | 3 |

## [Sprint 3: Полировка](https://github.com/Barzabel/fitness-app-backlog/milestone/3)

Фотографии, напоминания и оформление дополняют журнал. Перед сдачей проверяем удаление связанных данных.

До 28.01.2027. Объём спринта — 21 SP.

| Задача | Название | Тип | Приоритет | MoSCoW | SP |
| --- | --- | --- | --- | --- | ---: |
| [#8](https://github.com/Barzabel/fitness-app-backlog/issues/8) | Добавление фото к тренировке | feature | Low | Could | 5 |
| [#12](https://github.com/Barzabel/fitness-app-backlog/issues/12) | Напоминания о тренировках | feature | Low | Could | 5 |
| [#15](https://github.com/Barzabel/fitness-app-backlog/issues/15) | Удаление аккаунта | feature | Low | Could | 8 |
| [#20](https://github.com/Barzabel/fitness-app-backlog/issues/20) | Тёмная тема приложения | feature | Low | Could | 3 |

## Правила доски

После разбора задачи снимаем метку triage. Для начала работы переносим карточку из Todo в In Progress. На этом этапе одновременно ведём не больше двух задач. Изменение с тестами передаём в Review. Закрытие Issue переводит её в Done, повторное открытие возвращает в Todo.

Для нового изменения в основной ветке используем [шаблон Pull Request](../.github/pull_request_template.md). Условия выпуска приведены в [Definition of Done](definition-of-done.md).
