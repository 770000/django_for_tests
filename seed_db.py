"""Заполняет БД демо-пользователем и питомцем."""

from __future__ import annotations

import os
import sys

import django


def main() -> None:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    django.setup()

    from django.contrib.auth import get_user_model

    from pets.models import Pet

    User = get_user_model()

    user, user_created = User.objects.get_or_create(
        username="demo",
        defaults={"email": "demo@example.com"},
    )
    user.set_password("demo1234")
    user.save()

    pet, pet_created = Pet.objects.update_or_create(
        owner=user,
        defaults={
            "name": "Мурка",
            "hour": 8,
            "sleep": 70,
            "food": 70,
            "social": 70,
        },
    )

    print(f"Пользователь demo: {'создан' if user_created else 'обновлён'}")
    print(f"Питомец {pet.name}: {'создан' if pet_created else 'обновлён'}")
    print("Логин: demo")
    print("Пароль: demo1234")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        print(f"Ошибка: {exc}", file=sys.stderr)
        sys.exit(1)
