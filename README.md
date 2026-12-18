# Трекер полезных привычек (Atomic Habits API)

Бэкенд-приложение для трекинга полезных и приятных привычек, вдохновлённое книгой Джеймса Клира «Атомные привычки». Реализовано на базе **Django** и **Django REST Framework** с интеграцией **Telegram-бота** и отложенных задач **Celery** для напоминаний о выполнении привычек.

---

## Технологический стек

* **Язык и фреймворки:** Python 3.12+, Django, Django REST Framework
* **База данных:** PostgreSQL
* **Аутентификация:** JWT (`djangorestframework-simplejwt`)
* **Фоновые задачи и расписание:** Celery, Celery Beat, Redis
* **Интеграция:** Telegram Bot API
* **Документация API:** drf-yasg / drf-spectacular (Swagger / ReDoc)
* **Безопасность:** `django-cors-headers`
* **Управление зависимостями и тестирование:** Poetry, `coverage`, `flake8` (PEP 8)

---

## Основной функционал

1. **Управление привычками (CRUD):**
   * Создание, просмотр, редактирование и удаление собственных привычек.
   * Просмотр списка публичных привычек других пользователей (только для чтения).
   * Пагинация списков (по 5 привычек на страницу).
2. **Валидация бизнес-логики:**
   * Исключён одновременный выбор связанной привычки и вознаграждения.
   * Время выполнения привычки ограничено **120 секундами**.
   * В качестве связанной привычки можно указать только привычку с признаком приятной (`is_pleasant=True`).
   * У приятной привычки не может быть вознаграждения или связанной привычки.
   * Периодичность выполнения — не реже 1 раза в 7 дней (`periodicity <= 7`).
3. **Авторизация и права доступа:**
   * Регистрация и авторизация пользователей по JWT-токену.
   * Доступ к изменению и удалению привычек имеет только их владелец.
4. **Интеграция с Telegram и Celery:**
   * Периодическая задача Celery Beat проверяет расписание привычек и отправляет напоминания пользователям в Telegram по их `telegram_chat_id`.
5. **Документация и CORS:**
   * Автоматически сгенерированная интерактивная документация API (Swagger / ReDoc).
   * Настроен CORS для безопасного взаимодействия с фронтендом.

---

## Установка и запуск проекта

### 1. Клонирование репозитория и установка зависимостей

```bash
git clone https://github.com/sergey0875/DjangoRESTcersework.git
cd DjangoRESTcursework
poetry install
```

### 2. Настройка переменных окружения

Создайте файл `.env` в корневой директории проекта на основе `.env.template` и заполните его своими значениями:

```bash
cp .env.template .env
```

Пример содержимого `.env`:

```env
SECRET_KEY=your_django_secret_key
DEBUG=True

# База данных PostgreSQL
POSTGRES_DB=habits_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432

# Redis и Celery
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

# Telegram Bot
TELEGRAM_BOT_TOKEN=your_telegram_bot_token

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

### 3. Применение миграций и запуск сервера

```bash
poetry run python manage.py migrate
poetry run python manage.py runserver
```

### 4. Запуск Celery и Celery Beat (для напоминаний в Telegram)

В отдельных терминалах запустите воркер и планировщик (убедитесь, что Redis запущен):

```bash
# Запуск Celery worker
poetry run celery -A config worker -l INFO

# Запуск Celery beat (периодические задачи)
poetry run celery -A config beat -l INFO
```


## Основные эндпоинты API

### Пользователи (`users`)
* `POST /users/register/` — регистрация нового пользователя (с указанием `telegram_chat_id` при необходимости).
* `POST /users/api/token/` — получение JWT-токена авторизации.
* `POST /users/api/token/refresh/` — обновление JWT-токена.

### Привычки (`habits`)
* `GET /habits/habits/` — список привычек текущего пользователя (пагинация по 5 элементов).
* `POST /habits/habits/` — создание новой привычки.
* `GET /habits/habits/<id>/` — детальная информация о привычке.
* `PATCH /habits/habits/<id>/` — редактирование привычки (только владелец).
* `DELETE /habits/habits/<id>/` — удаление привычки (только владелец).
* `GET /habits/public/` — список публичных привычек (`is_public=True`) с пагинацией.

### Документация API
* `GET /swagger/` — интерактивная документация Swagger UI.
* `GET /redoc/` — документация ReDoc.

---

## Тестирование и качество кода

Проект покрыт тестами (CRUD привычек, валидаторы, права доступа, пагинация, интеграция с Telegram).

### Запуск тестов и проверка покрытия

```bash
poetry run coverage run --source='.' manage.py test
poetry run coverage report
```


