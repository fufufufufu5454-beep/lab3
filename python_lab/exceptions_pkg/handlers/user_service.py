"""
Модуль exceptions_pkg.handlers.user_service
Сервіс управління профілями користувачів.
Використовує відносний імпорт між модулями одного пакету.
"""
from __future__ import annotations

import json
# Відносний імпорт між модулями одного пакету (Task 3 — вимога 2)
from ..models.errors import AppError, ValidationError, ResourceAccessError, BusinessLogicError

_USER_DB: dict[str, dict] = {}


def validate_user(username: str, email: str) -> None:
    """Перевіряє коректність даних користувача.

    Args:
        username: Ім'я (3–20 символів, лише [a-z0-9_]).
        email:    Адреса електронної пошти (має містити @).

    Raises:
        ValidationError: якщо будь-яке поле некоректне.
    """
    if not (3 <= len(username) <= 20) or not username.replace("_", "").isalnum():
        raise ValidationError(
            "Ім'я має бути 3–20 символів, лише літери/цифри/підкреслення",
            field_name="username",
        )
    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValidationError("Некоректна адреса електронної пошти", field_name="email")


def register_user(username: str, email: str) -> None:
    """Реєструє нового користувача.

    Args:
        username: Ім'я користувача.
        email:    Електронна пошта.

    Raises:
        ValidationError:    при некоректних даних.
        BusinessLogicError: якщо користувач вже існує.
    """
    validate_user(username, email)
    if username in _USER_DB:
        raise BusinessLogicError(
            f"Користувач '{username}' вже зареєстрований",
            rule="unique_username",
        )
    _USER_DB[username] = {"email": email}
    print(f"  [OK] Зареєстровано: {username} <{email}>")


def get_profile_from_file(path: str) -> dict:
    """Завантажує профіль із JSON-файлу.

    Args:
        path: Шлях до файлу.

    Returns:
        Словник з даними профілю.

    Raises:
        ResourceAccessError: ланцюжок від FileNotFoundError / JSONDecodeError.
    """
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError as exc:
        raise ResourceAccessError("Профіль не знайдено", resource_id=path) from exc
    except json.JSONDecodeError as exc:
        raise ResourceAccessError("Пошкоджений JSON-файл", resource_id=path) from exc
