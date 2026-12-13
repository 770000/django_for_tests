# Запуск

## Требования

- Python 3.12+
- Windows 11 (или другая ОС с Python)

## Установка

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python seed_db.py
python manage.py runserver
```

Открой [http://127.0.0.1:8000](http://127.0.0.1:8000).

## Демо-аккаунт

После `seed_db.py`:

| Поле   | Значение   |
|--------|------------|
| логин  | `demo`     |
| пароль | `demo1234` |

## Документация MkDocs

```powershell
mkdocs serve
```

По умолчанию: [http://127.0.0.1:8000](http://127.0.0.1:8000) — если занят Django, укажи другой порт:

```powershell
mkdocs serve -a 127.0.0.1:8001
```

Сборка статики:

```powershell
mkdocs build
```
