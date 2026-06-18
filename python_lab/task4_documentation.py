"""
Завдання 4. Документування коду: docstrings, анотації типів та інтроспекція.

Стиль docstrings: Google Style (вибраний за чіткою секційною структурою,
зручністю для автогенерації HTML через Sphinx+napoleon та читабельністю
в консолі через help()).

Цей модуль демонструє:
  - docstrings Google Style для всіх публічних функцій, класів та методів
  - анотації типів (≥5 функцій, ≥2 типи з typing)
  - інтроспекцію: __doc__, __name__, __annotations__, help()
"""

from __future__ import annotations

from typing import Optional, Union
import math


# ══════════════════════════════════════════════════════════
# Клас: MathVector
# ══════════════════════════════════════════════════════════

class MathVector:
    """Двовимірний вектор із базовими математичними операціями.

    Надає зручний інтерфейс для роботи з 2D-векторами:
    додавання, скалярний добуток, нормалізація та обчислення
    довжини. Усі операції повертають нові об'єкти (незмінний стиль).

    Attributes:
        x: Компонента вектора по осі X.
        y: Компонента вектора по осі Y.

    Example:
        >>> v = MathVector(3.0, 4.0)
        >>> v.length()
        5.0
    """

    def __init__(self, x: float, y: float) -> None:
        """Ініціалізує вектор заданими компонентами.

        Args:
            x: Компонента по осі X.
            y: Компонента по осі Y.
        """
        self.x: float = x
        self.y: float = y

    def __repr__(self) -> str:
        """Повертає рядкове представлення вектора.

        Returns:
            Рядок формату MathVector(x=..., y=...).
        """
        return f"MathVector(x={self.x}, y={self.y})"

    def length(self) -> float:
        """Обчислює евклідову довжину вектора.

        Returns:
            Довжина вектора (невід'ємне дійсне число).

        Example:
            >>> MathVector(0.0, 5.0).length()
            5.0
        """
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def add(self, other: MathVector) -> MathVector:
        """Додає поточний вектор до іншого і повертає результат.

        Args:
            other: Інший вектор для додавання.

        Returns:
            Новий вектор — сума двох векторів.
        """
        return MathVector(self.x + other.x, self.y + other.y)

    def dot(self, other: MathVector) -> float:
        """Обчислює скалярний добуток двох векторів.

        Args:
            other: Другий вектор.

        Returns:
            Скалярний добуток (дійсне число).
        """
        return self.x * other.x + self.y * other.y

    def normalize(self) -> Optional[MathVector]:
        """Повертає одиничний вектор того самого напряму.

        Returns:
            Нормалізований вектор, або None якщо довжина дорівнює нулю.
        """
        mag = self.length()
        if mag == 0.0:
            return None
        return MathVector(self.x / mag, self.y / mag)

    def scale(self, factor: Union[int, float]) -> MathVector:
        """Масштабує вектор на заданий скаляр.

        Args:
            factor: Коефіцієнт масштабування (ціле або дійсне число).

        Returns:
            Новий масштабований вектор.
        """
        return MathVector(self.x * factor, self.y * factor)


# ══════════════════════════════════════════════════════════
# Окремі функції з анотаціями типів
# ══════════════════════════════════════════════════════════

def clamp(value: float, low: float, high: float) -> float:
    """Обмежує значення у заданому діапазоні [low, high].

    Args:
        value: Вхідне значення.
        low:   Нижня межа діапазону.
        high:  Верхня межа діапазону.

    Returns:
        value, якщо воно у діапазоні; low або high — якщо виходить за межі.

    Raises:
        ValueError: якщо low > high.

    Example:
        >>> clamp(10.0, 0.0, 5.0)
        5.0
    """
    if low > high:
        raise ValueError(f"Нижня межа ({low}) не може перевищувати верхню ({high})")
    return max(low, min(value, high))


def safe_divide(numerator: float, denominator: float,
                default: Optional[float] = None) -> Optional[float]:
    """Безпечно ділить два числа, повертаючи default замість ZeroDivisionError.

    Args:
        numerator:   Ділене.
        denominator: Дільник.
        default:     Значення, що повертається при нульовому дільнику (за замовчуванням None).

    Returns:
        Результат ділення або default.
    """
    if denominator == 0:
        return default
    return numerator / denominator


def describe_number(n: Union[int, float]) -> str:
    """Повертає текстовий опис числа (знак, парність для цілих).

    Args:
        n: Число для аналізу.

    Returns:
        Рядок-опис числа.
    """
    sign = "від'ємне" if n < 0 else ("нуль" if n == 0 else "додатне")
    parity = ""
    if isinstance(n, int):
        parity = ", парне" if n % 2 == 0 else ", непарне"
    return f"{n}: {sign}{parity}"


def vectors_angle_deg(v1: MathVector, v2: MathVector) -> Optional[float]:
    """Обчислює кут між двома векторами у градусах.

    Args:
        v1: Перший вектор.
        v2: Другий вектор.

    Returns:
        Кут у градусах або None, якщо один із векторів нульовий.
    """
    mag = v1.length() * v2.length()
    if mag == 0:
        return None
    cos_angle = clamp(v1.dot(v2) / mag, -1.0, 1.0)
    return math.degrees(math.acos(cos_angle))


def summarize_vectors(vectors: list[MathVector]) -> dict[str, float]:
    """Обчислює статистику для списку векторів.

    Args:
        vectors: Список об'єктів MathVector.

    Returns:
        Словник зі статистикою: count, total_length, avg_length, max_length.

    Raises:
        ValueError: якщо список порожній.
    """
    if not vectors:
        raise ValueError("Список векторів порожній")
    lengths = [v.length() for v in vectors]
    return {
        "count": float(len(lengths)),
        "total_length": sum(lengths),
        "avg_length": sum(lengths) / len(lengths),
        "max_length": max(lengths),
    }


# ══════════════════════════════════════════════════════════
# Блок інтроспекції
# ══════════════════════════════════════════════════════════

def run_introspection() -> None:
    """Демонструє інтроспекцію: __doc__, __name__, __annotations__, help()."""
    print("\n═══ Інтроспекція ═══")

    # __name__ та __doc__ модуля
    import task4_documentation as this_module
    print(f"  Модуль __name__     : {this_module.__name__}")
    print(f"  Модуль __doc__ (1-й рядок): {this_module.__doc__.splitlines()[1].strip()}")

    # __annotations__ функцій
    print(f"\n  clamp.__annotations__       : {clamp.__annotations__}")
    print(f"  safe_divide.__annotations__ : {safe_divide.__annotations__}")

    # __doc__ класу та методу
    print(f"\n  MathVector.__doc__ (скорочено):")
    print("    " + MathVector.__doc__.splitlines()[1].strip())

    print(f"\n  MathVector.length.__name__  : {MathVector.length.__name__}")
    print(f"  MathVector.scale.__annotations__: {MathVector.scale.__annotations__}")

    # help() — виводить повну документацію
    print("\n─── help(MathVector) ───")
    help(MathVector)

    print("\n─── help(clamp) ───")
    help(clamp)


# ══════════════════════════════════════════════════════════
# Порівняння стилів docstrings (у звіті)
# ══════════════════════════════════════════════════════════
# Google Style  — вибраний у цьому проекті:
#   Переваги: читабельний в консолі, підтримка Sphinx+napoleon,
#             легко писати вручну, чітке секційне форматування.
#   Обмеження: потребує sphinx.ext.napoleon для HTML-генерації.
#
# NumPy Style:
#   Переваги: поширений у науковому Python (numpy, scipy, pandas),
#             зручний для функцій з великою кількістю параметрів.
#   Обмеження: більш багатослівний, потребує napoleon так само.
#
# reStructuredText Style:
#   Переваги: нативний для Sphinx (без napoleon), стандарт PEP 257.
#   Обмеження: важко читати «сирий» текст у консолі через `:param:` теги.
#
# Критерій вибору Google Style для цього проекту:
#   Проект навчальний, важлива читабельність у help() та VS Code hover.
#   Google Style дає найкращий баланс між читабельністю та Sphinx-підтримкою.


if __name__ == "__main__":
    print("=== Демонстрація Task 4: документування та анотації типів ===")

    v1 = MathVector(3.0, 4.0)
    v2 = MathVector(1.0, 0.0)

    print(f"\n  {v1}")
    print(f"  Довжина v1 : {v1.length()}")
    print(f"  v1 + v2    : {v1.add(v2)}")
    print(f"  v1 · v2    : {v1.dot(v2)}")
    print(f"  v1 норм.   : {v1.normalize()}")
    print(f"  v1 × 2     : {v1.scale(2)}")
    print(f"  Кут між v1 і v2: {vectors_angle_deg(v1, v2):.2f}°")

    print(f"\n  clamp(10, 0, 5)           : {clamp(10.0, 0.0, 5.0)}")
    print(f"  safe_divide(10, 0)        : {safe_divide(10.0, 0.0, default=-1.0)}")
    print(f"  describe_number(-4)       : {describe_number(-4)}")

    stats = summarize_vectors([v1, v2, MathVector(0.0, 1.0)])
    print(f"  summarize_vectors (3 вект.): {stats}")

    run_introspection()
