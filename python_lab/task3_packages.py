"""
Завдання 3. Організація коду в модулі та пакети.
Головний модуль — демонструє всі три форми імпорту та блок __name__ == "__main__".

Структура пакету:
    python_lab/
    ├── task3_packages.py          ← цей файл (головний скрипт)
    ├── exceptions_pkg/
    │   ├── __init__.py            (реекспорт, __all__)
    │   ├── models/
    │   │   ├── __init__.py
    │   │   └── errors.py          (AppError, ValidationError, ...)
    │   └── handlers/
    │       ├── __init__.py
    │       └── user_service.py    (register_user, get_profile_from_file)
    └── utils_pkg/
        ├── __init__.py            (реекспорт)
        └── helpers/
            ├── __init__.py
            └── formatters.py      (format_error_report, format_user_table)
"""

# ── Форма 1: абсолютний імпорт цілого модуля ──────────────────────────────
import exceptions_pkg.models.errors as errors_module

# ── Форма 2: вибірковий імпорт конкретних імен (from ... import ...) ───────
from exceptions_pkg import AppError, ValidationError, BusinessLogicError
from exceptions_pkg.handlers.user_service import register_user

# ── Форма 3: вибірковий імпорт з utils_pkg ────────────────────────────────
from utils_pkg import format_error_report, format_user_table


def demo_all_import_forms() -> None:
    """Демонструє використання всіх трьох форм імпорту."""
    print("\n═══ Демо форм імпорту ═══")

    # Форма 1 — звертаємось до класу через псевдонім модуля
    err = errors_module.ValidationError("тест форми 1", field_name="demo")
    print(f"  Форма 1 (через модуль): {err}")

    # Форма 2 — використовуємо прямо імпортований клас
    try:
        raise BusinessLogicError("тест форми 2", rule="demo_rule")
    except AppError as exc:
        print(f"  Форма 2 (прямий імпорт): {exc}")

    # Форма 3 — утиліта з utils_pkg
    report = format_error_report({"type": "Demo", "code": 0, "message": "форма 3"})
    print(f"  Форма 3 (utils_pkg):\n{report}")


def demo_registration() -> None:
    """Реєструє кількох користувачів і виводить таблицю."""
    print("\n═══ Реєстрація користувачів ═══")

    users_data = [
        ("bob_user", "bob@example.com"),
        ("alice", "alice@example.com"),
        ("x", "bad"),                     # ✗ ValidationError
        ("alice", "alice2@example.com"),  # ✗ BusinessLogicError
    ]
    registered: list[dict] = []

    for username, email in users_data:
        try:
            register_user(username, email)
            registered.append({"name": username, "email": email})
        except ValidationError as exc:
            print(f"  [Валідація] {exc}")
        except BusinessLogicError as exc:
            print(f"  [Бізнес-логіка] {exc}")

    print("\n  Зареєстровані користувачі:")
    print(format_user_table(registered))


def demo_all_star_import() -> None:
    """Перевіряє, що __all__ у exceptions_pkg обмежує імпорт через *."""
    print("\n═══ Перевірка __all__ ═══")
    # from exceptions_pkg import * — у демонстраційному блоці
    import exceptions_pkg
    exported = exceptions_pkg.__all__
    print(f"  __all__ = {exported}")
    print("  Тільки ці імена доступні при 'from exceptions_pkg import *'")


# ── Блок __name__ == "__main__" ────────────────────────────────────────────
if __name__ == "__main__":
    # Виконується лише при прямому запуску: python task3_packages.py
    # При імпорті цього модуля блок пропускається.
    print("Запуск як самостійна програма (python task3_packages.py)")
    demo_all_import_forms()
    demo_registration()
    demo_all_star_import()
else:
    # При імпорті — тільки повідомлення, без побічних ефектів
    print(f"  [Модуль task3_packages імпортовано як частину пакету: {__name__}]")
