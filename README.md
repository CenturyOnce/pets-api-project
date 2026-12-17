# Pets Shop API (Django Rest Framework)

RESTful API для интернет-магазина домашних животных с JWT-аутентификацией, пагинацией и Swagger-документацией.

## Возможности

- ✅ CRUD для категорий, животных и отзывов
- ✅ JWT-аутентификация (регистрация, логин, обновление токена)
- ✅ Пагинация для всех списковых представлений
- ✅ Поиск и фильтрация по полям
- ✅ Swagger-документация с кнопкой Authorize
- ✅ 3 связанные таблицы в БД (Category → Pet → Review)
- ✅ Разграничение прав доступа (публичное чтение, авторизованная запись)

## Технологический стек

| Технология | Назначение |
|---|---|
| **Python 3.10+** | Язык программирования |
| **Django 4.2 LTS** | Веб-фреймворк |
| **Django Rest Framework** | Построение API |
| **SimpleJWT** | JWT-аутентификация |
| **drf-spectacular** | Swagger-документация |
| **SQLite** | База данных (по умолчанию) |

## Структура данных

```
Category (Категория)
├── id
├── name
├── description
└── created_at

Pet (Животное)
├── id
├── name
├── category (ForeignKey → Category)
├── breed
├── age_months
├── price
├── description
├── is_available
└── created_at

Review (Отзыв)
├── id
├── pet (ForeignKey → Pet)
├── author (ForeignKey → User)
├── rating (1-5)
├── comment
└── created_at
```

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone https://github.com/CentForNothing/pets-api-project.git
cd pets-api-project
```

### 2. Создание виртуального окружения

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Применение миграций

```bash
python manage.py migrate
```

### 5. Запуск сервера

```bash
python manage.py runserver
```

API будет доступно по адресу: [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/)

Swagger-документация: [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)

## Использование API

### 1. Регистрация пользователя

```bash
POST /api/auth/register/
Content-Type: application/json

{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123",
    "password_confirm": "testpass123"
}
```

### 2. Получение JWT-токена

```bash
POST /api/auth/login/
Content-Type: application/json

{
    "username": "testuser",
    "password": "testpass123"
}
```

Ответ:
```json
{
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 3. Использование токена

Добавьте заголовок `Authorization` во все защищённые запросы:

```bash
GET /api/pets/
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc...
```

### 4. Swagger UI

1. Откройте [http://127.0.0.1:8000/api/docs/](http://127.0.0.1:8000/api/docs/)
2. Нажмите кнопку **"Authorize"** (правый верхний угол).
3. Введите: `Bearer YOUR_ACCESS_TOKEN`
4. Нажмите **Authorize**.
5. Теперь вы можете тестировать все endpoints прямо из браузера.

## Endpoints

### Аутентификация

| Метод | URL | Описание |
|---|---|---|
| POST | `/api/auth/register/` | Регистрация |
| POST | `/api/auth/login/` | Получение JWT |
| POST | `/api/auth/refresh/` | Обновление токена |

### Категории

| Метод | URL | Описание | Доступ |
|---|---|---|---|
| GET | `/api/categories/` | Список категорий | Публичный |
| POST | `/api/categories/` | Создать категорию | Авторизованные |
| GET | `/api/categories/{id}/` | Детали категории | Публичный |
| PUT | `/api/categories/{id}/` | Обновить | Авторизованные |
| DELETE | `/api/categories/{id}/` | Удалить | Авторизованные |

### Животные

| Метод | URL | Описание | Доступ |
|---|---|---|---|
| GET | `/api/pets/` | Список животных (пагинация) | Публичный |
| POST | `/api/pets/` | Добавить животное | Авторизованные |
| GET | `/api/pets/{id}/` | Детали животного | Публичный |
| PUT | `/api/pets/{id}/` | Обновить | Авторизованные |
| DELETE | `/api/pets/{id}/` | Удалить | Авторизованные |

**Параметры запроса:**
- `?search=собака` — поиск по названию, породе, описанию
- `?ordering=-price` — сортировка по цене (убывание)

### Отзывы

| Метод | URL | Описание | Доступ |
|---|---|---|---|
| GET | `/api/reviews/` | Список отзывов | Публичный |
| POST | `/api/reviews/` | Добавить отзыв | Авторизованные |
| GET | `/api/reviews/{id}/` | Детали отзыва | Публичный |
| PUT | `/api/reviews/{id}/` | Обновить | Авторизованные (только свой) |
| DELETE | `/api/reviews/{id}/` | Удалить | Авторизованные (только свой) |

**Параметры запроса:**
- `?pet_id=1` — фильтрация отзывов по животному

## Пагинация

Все списковые endpoints возвращают данные в формате:

```json
{
    "count": 25,
    "next": "http://127.0.0.1:8000/api/pets/?page=2",
    "previous": null,
    "results": [
        {
            "id": 1,
            "name": "Барсик",
            "category": 1,
            "breed": "Персидская",
            ...
        }
    ]
}
```

По умолчанию: 10 записей на страницу.

## Вариант задания

**Вариант 9:** API для Интернет-магазина продажи домашних животных.