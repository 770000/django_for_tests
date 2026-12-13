# Питомец (Django)

Простой сайт на Django с авторизацией и одной страницей питомца. У питомца в БД хранятся показатели сон, еда и общение.
## Требования

- Python 3.12+
- Windows 11 (или другая ОС с Python)

## Установка и запуск

В корне проекта:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python seed_db.py
python manage.py runserver
```

Открой http://127.0.0.1:8000

## Демо-аккаунт

После `seed_db.py`:

- логин: `demo`
- пароль: `demo1234`

## Что внутри

- `pets` — модель питомца, страница и смена времени через форму
- `login` / `logout` — встроенная авторизация Django
- `seed_db.py` — создание демо-пользователя и питомца
- `docs/` + `mkdocs.yml` — документация MkDocs

## Документация

```powershell
mkdocs serve -a 127.0.0.1:8001
```

## Jenkins

Простой `Jenkinsfile`: тесты Django и сборка MkDocs → артефакт `docs-site.zip`.

В Jenkins: **New Item → Pipeline → Pipeline script from SCM**. Нужен агент с `python3`.

После скачивания распакуй архив и открывай `index.html` (или `mkdocs serve`). В `mkdocs.yml` стоит `use_directory_urls: false`, чтобы страницы работали из файлов, а не только с HTTP-сервера.
