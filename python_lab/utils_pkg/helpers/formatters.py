"""
Модуль utils_pkg.helpers.formatters
Утиліти для форматування звітів та виводу даних.
"""
from __future__ import annotations
from typing import Optional


def format_error_report(error_dict: dict[str, str | int],
                        title: Optional[str] = None) -> str:
    """Форматує словник помилки у читабельний рядок-звіт.

    Args:
        error_dict: Словник з полями type, code, message (і опціональними).
        title:      Заголовок звіту (за замовчуванням «ЗВІТ ПРО ПОМИЛКУ»).

    Returns:
        Відформатований текстовий рядок.
    """
    header = title or "ЗВІТ ПРО ПОМИЛКУ"
    lines = [f"{'─' * 40}", f"  {header}", f"{'─' * 40}"]
    for key, value in error_dict.items():
        lines.append(f"  {key:<12}: {value}")
    lines.append(f"{'─' * 40}")
    return "\n".join(lines)


def format_user_table(users: list[dict[str, str]]) -> str:
    """Форматує список користувачів у вигляді таблиці.

    Args:
        users: Список словників з ключами name та email.

    Returns:
        Рядок-таблиця користувачів.
    """
    if not users:
        return "  (немає зареєстрованих користувачів)"
    col1, col2 = "Ім'я", "Email"
    header = f"  {col1:<20} {col2:<30}"
    separator = f"  {'─' * 20} {'─' * 30}"
    rows = [f"  {u.get('name', ''):<20} {u.get('email', ''):<30}" for u in users]
    return "\n".join([header, separator] + rows)
