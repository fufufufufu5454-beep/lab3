"""
Пакет exceptions_pkg — доменні виключення та обробники.

Реекспортує ключові класи, щоб зовнішній код міг писати:
    from exceptions_pkg import AppError, ValidationError
замість повного шляху до підмодуля.
"""
from exceptions_pkg.models.errors import AppError, ValidationError, ResourceAccessError, BusinessLogicError

__all__ = ["AppError", "ValidationError", "ResourceAccessError", "BusinessLogicError"]
