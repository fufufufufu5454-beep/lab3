"""
Модуль exceptions_pkg.models.errors
Визначає ієрархію доменних виключень застосунку.
"""
from __future__ import annotations


class AppError(Exception):
    """Базовий клас усіх доменних виключень застосунку."""

    def __init__(self, message: str, error_code: int = 0) -> None:
        super().__init__(message)
        self.error_code: int = error_code

    def __str__(self) -> str:
        code_part = f" [код {self.error_code}]" if self.error_code else ""
        return f"{self.__class__.__name__}{code_part}: {super().__str__()}"

    def to_dict(self) -> dict:
        """Серіалізує виключення у словник."""
        return {
            "type": self.__class__.__name__,
            "code": self.error_code,
            "message": str(super().__str__()),
        }


class ValidationError(AppError):
    """Помилка валідації поля вхідних даних."""

    def __init__(self, message: str, field_name: str, error_code: int = 1001) -> None:
        super().__init__(message, error_code)
        self.field_name: str = field_name

    def __str__(self) -> str:
        return f"{super().__str__()} (поле: '{self.field_name}')"

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["field"] = self.field_name
        return d


class ResourceAccessError(AppError):
    """Помилка доступу до зовнішнього ресурсу."""

    def __init__(self, message: str, resource_id: str, error_code: int = 2001) -> None:
        super().__init__(message, error_code)
        self.resource_id: str = resource_id

    def __str__(self) -> str:
        return f"{super().__str__()} (ресурс: '{self.resource_id}')"

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["resource_id"] = self.resource_id
        return d


class BusinessLogicError(AppError):
    """Порушення бізнес-правила предметної області."""

    def __init__(self, message: str, rule: str, error_code: int = 3001) -> None:
        super().__init__(message, error_code)
        self.rule: str = rule

    def __str__(self) -> str:
        return f"{super().__str__()} (правило: '{self.rule}')"

    def to_dict(self) -> dict:
        d = super().to_dict()
        d["rule"] = self.rule
        return d
