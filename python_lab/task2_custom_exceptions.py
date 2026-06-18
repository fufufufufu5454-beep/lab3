"""
Завдання 2. Ієрархія власних виключень та ланцюжки виключень.
Предметна область: сервіс управління профілями користувачів.
"""

from __future__ import annotations
import json


# ═══════════════════════════════════════════════
# Ієрархія виключень
# ═══════════════════════════════════════════════

class AppError(Exception):
    """Базовий клас усіх доменних виключень застосунку.

    Всі бізнес-помилки наслідують від AppError, що дозволяє
    перехоплювати будь-яку помилку застосунку одним блоком.
    """

    def __init__(self, message: str, error_code: int = 0) -> None:
        """Ініціалізує базове виключення.

        Args:
            message:    Людино-читабельний опис помилки.
            error_code: Числовий код помилки (0 = не вказано).
        """
        super().__init__(message)
        self.error_code: int = error_code

    def __str__(self) -> str:
        code_part = f" [код {self.error_code}]" if self.error_code else ""
        return f"{self.__class__.__name__}{code_part}: {super().__str__()}"

    def to_dict(self) -> dict:
        """Серіалізує виключення у словник для передачі через мережу.

        Returns:
            Словник з полями type, code та message.
        """
        return {
            "type": self.__class__.__name__,
            "code": self.error_code,
            "message": str(super().__str__()),
        }


class ValidationError(AppError):
    """Помилка валідації вхідних даних.

    Піднімається, коли поле не відповідає очікуваному формату
    або обмеженням (довжина, тип, регулярний вираз тощо).
    """

    def __init__(self, message: str, field_name: str, error_code: int = 1001) -> None:
        """Ініціалізує ValidationError.

        Args:
            message:    Опис порушення.
            field_name: Назва поля, що не пройшло перевірку.
            error_code: Числовий код (за замовчуванням 1001).
        """
        super().__init__(message, error_code)
        self.field_name: str = field_name

    def __str__(self) -> str:
        return f"{super().__str__()} (поле: '{self.field_name}')"

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["field"] = self.field_name
        return d


class ResourceAccessError(AppError):
    """Помилка доступу до ресурсу (файл, база даних, API).

    Піднімається при неможливості прочитати, записати або
    знайти зовнішній ресурс.
    """

    def __init__(self, message: str, resource_id: str, error_code: int = 2001) -> None:
        """Ініціалізує ResourceAccessError.

        Args:
            message:     Опис проблеми доступу.
            resource_id: Ідентифікатор ресурсу (шлях, URL, ключ).
            error_code:  Числовий код (за замовчуванням 2001).
        """
        super().__init__(message, error_code)
        self.resource_id: str = resource_id

    def __str__(self) -> str:
        return f"{super().__str__()} (ресурс: '{self.resource_id}')"

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["resource_id"] = self.resource_id
        return d


class BusinessLogicError(AppError):
    """Порушення бізнес-правила.

    Піднімається, коли дані формально коректні, але суперечать
    правилам предметної області (наприклад, дублікат запису).
    """

    def __init__(self, message: str, rule: str, error_code: int = 3001) -> None:
        """Ініціалізує BusinessLogicError.

        Args:
            message:    Опис порушеного правила.
            rule:       Назва або ідентифікатор бізнес-правила.
            error_code: Числовий код (за замовчуванням 3001).
        """
        super().__init__(message, error_code)
        self.rule: str = rule

    def __str__(self) -> str:
        return f"{super().__str__()} (правило: '{self.rule}')"

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["rule"] = self.rule
        return d


# ═══════════════════════════════════════════════
# Сервіс користувачів (піднімає виключення)
# ═══════════════════════════════════════════════

# Імітація "бази даних" у пам'яті
_USER_DB: dict[str, dict] = {}


def _load_profile_from_file(path: str) -> dict:
    """Внутрішня функція: читає профіль з JSON-файлу.

    Args:
        path: Шлях до файлу профілю.

    Returns:
        Словник з даними профілю.

    Raises:
        ResourceAccessError: якщо файл не знайдено або JSON некоректний
                             (ланцюжок raise ... from ...).
    """
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError as exc:
        raise ResourceAccessError(
            f"Профіль не знайдено у файловій системі",
            resource_id=path,
        ) from exc                          # ← ланцюжок виключень
    except json.JSONDecodeError as exc:
        raise ResourceAccessError(
            "Файл профілю пошкоджений (невалідний JSON)",
            resource_id=path,
        ) from exc                          # ← ланцюжок виключень


def validate_user(username: str, email: str) -> None:
    """Перевіряє коректність даних користувача.

    Args:
        username: Ім'я користувача (3–20 символів, лише [a-z0-9_]).
        email:    Електронна пошта (має містити @).

    Raises:
        ValidationError: якщо ім'я або email не відповідають вимогам.
    """
    if not (3 <= len(username) <= 20) or not username.replace("_", "").isalnum():
        raise ValidationError(
            "Ім'я має бути 3–20 символів, лише літери/цифри/підкреслення",
            field_name="username",
        )
    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValidationError(
            "Некоректна адреса електронної пошти",
            field_name="email",
        )


def register_user(username: str, email: str) -> None:
    """Реєструє нового користувача у системі.

    Args:
        username: Ім'я користувача.
        email:    Електронна пошта.

    Raises:
        ValidationError:    якщо дані некоректні.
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
    """Завантажує профіль користувача з файлу.

    Args:
        path: Шлях до JSON-файлу.

    Returns:
        Словник профілю.

    Raises:
        ResourceAccessError: якщо файл недоступний.
    """
    return _load_profile_from_file(path)


# ═══════════════════════════════════════════════
# Демонстрація
# ═══════════════════════════════════════════════

def _demo_validation() -> None:
    print("\n─── Демо: ValidationError ───")
    try:
        register_user("ab", "not_an_email")   # ✗ занадто коротке ім'я
    except ValidationError as exc:
        print(f"  Перехоплено конкретне: {exc}")
        print(f"  to_dict: {exc.to_dict()}")


def _demo_business_logic() -> None:
    print("\n─── Демо: BusinessLogicError ───")
    register_user("alice", "alice@example.com")   # ✓ перша реєстрація
    try:
        register_user("alice", "alice2@example.com")  # ✗ дублікат
    except BusinessLogicError as exc:
        print(f"  Перехоплено конкретне: {exc}")
    except AppError as exc:
        # Базовий клас — «запасний» обробник для будь-якої помилки застосунку
        print(f"  Перехоплено базовий AppError: {exc}")


def _demo_exception_chaining() -> None:
    print("\n─── Демо: ланцюжок виключень (raise ... from ...) ───")
    try:
        get_profile_from_file("nonexistent_profile.json")
    except ResourceAccessError as exc:
        print(f"  Доменне виключення: {exc}")
        print(f"  Причина (__cause__): {exc.__cause__!r}")
        print(f"  Тип першопричини: {type(exc.__cause__).__name__}")


def _demo_reraise() -> None:
    print("\n─── Демо: повторне піднесення (bare raise) ───")
    def process_with_logging(username: str, email: str) -> None:
        try:
            register_user(username, email)
        except AppError as exc:
            # Побічна дія: логування
            print(f"  [LOG] Записуємо помилку у журнал: {exc.to_dict()}")
            raise   # передаємо виключення далі без зміни

    try:
        process_with_logging("x", "bad")   # ✗ ValidationError
    except ValidationError as exc:
        print(f"  [ВЕРХНІЙ РІВЕНЬ] Отримано після re-raise: {exc}")


def _demo_base_class_catch() -> None:
    print("\n─── Демо: перехоплення через базовий клас ───")
    cases = [
        ("alice", "alice@example.com"),  # BusinessLogicError (вже існує)
        ("!!!", "x@y.z"),                # ValidationError
    ]
    for username, email in cases:
        try:
            register_user(username, email)
        except AppError as exc:
            # Перехоплюємо будь-яку помилку застосунку одним блоком
            print(f"  AppError → {exc}")


if __name__ == "__main__":
    _demo_validation()
    _demo_business_logic()
    _demo_exception_chaining()
    _demo_reraise()
    _demo_base_class_catch()
