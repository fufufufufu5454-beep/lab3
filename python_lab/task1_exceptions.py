"""
Завдання 1. Обробка виключень: try/except/else/finally
Предметна область: робота з файлами та числовим вводом.
"""

import json
import contextlib


# ─────────────────────────────────────────────
# Сценарій 1: базовий try/except
# ─────────────────────────────────────────────
def scenario_1_basic(filename: str) -> None:
    """Читає числа з файлу і підсумовує їх (базовий try/except).

    Перехоплює FileNotFoundError — файл може не існувати,
    та ValueError — рядок може не бути числом.

    Args:
        filename: Шлях до текстового файлу з числами (по одному на рядок).
    """
    print("\n=== Сценарій 1: базовий try/except ===")
    try:
        with open(filename, encoding="utf-8") as f:
            numbers = [int(line.strip()) for line in f if line.strip()]
        print(f"  Сума чисел: {sum(numbers)}")
    except FileNotFoundError:
        # Файл відсутній — повідомляємо, не падаємо
        print(f"  [ПОМИЛКА] Файл '{filename}' не знайдено.")
    except ValueError as exc:
        # Рядок у файлі не є цілим числом
        print(f"  [ПОМИЛКА] Невірний формат даних: {exc}")


# ─────────────────────────────────────────────
# Сценарій 2: try/except/else/finally
# ─────────────────────────────────────────────
def scenario_2_full(json_path: str) -> dict | None:
    """Завантажує JSON-конфігурацію (повна конструкція try/except/else/finally).

    - except: перехоплює FileNotFoundError та json.JSONDecodeError
    - else:   виконується тільки при успішному читанні
    - finally: завжди виводить статус операції

    Args:
        json_path: Шлях до JSON-файлу.

    Returns:
        Словник з конфігурацією або None при помилці.
    """
    print("\n=== Сценарій 2: try/except/else/finally ===")
    result = None
    try:
        with open(json_path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"  [ПОМИЛКА] Файл '{json_path}' не існує.")
    except json.JSONDecodeError as exc:
        print(f"  [ПОМИЛКА] Некоректний JSON: {exc}")
    else:
        # Блок else — спрацьовує лише якщо try пройшов без виключень
        result = data
        print(f"  [УСПІХ] Завантажено ключів: {list(data.keys())}")
    finally:
        # Блок finally — завжди, незалежно від результату
        print("  [FINALLY] Операція завантаження JSON завершена.")
    return result


# ─────────────────────────────────────────────
# Сценарій 3: перехоплення кількох типів в одному except
# ─────────────────────────────────────────────
def scenario_3_multi_except(value: str) -> None:
    """Парсить рядок як float і ділить 100 на нього.

    Перехоплює (ValueError, ZeroDivisionError) одним блоком —
    обидва типи є варіантами «некоректного вводу».

    Args:
        value: Рядок, що має бути числом (не нулем).
    """
    print("\n=== Сценарій 3: кілька типів в одному except ===")
    try:
        number = float(value)
        result = 100 / number
    except (ValueError, ZeroDivisionError) as exc:
        # ValueError  — не можна перетворити рядок у число
        # ZeroDivisionError — ділення на нуль
        print(f"  [ПОМИЛКА] {type(exc).__name__}: {exc}")
    else:
        print(f"  [УСПІХ] 100 / {value} = {result:.4f}")
    finally:
        print("  [FINALLY] Обробку вводу завершено.")


# ─────────────────────────────────────────────
# Контекстний менеджер (with)
# ─────────────────────────────────────────────
@contextlib.contextmanager
def managed_file_writer(path: str):
    """Власний контекстний менеджер для запису у файл.

    Замінює явний try/finally: гарантує закриття файлу та
    виводить діагностику без потреби у ручному f.close().

    Args:
        path: Шлях до файлу для запису.

    Yields:
        Відкритий файловий об'єкт.
    """
    print(f"\n=== Контекстний менеджер: відкриваємо '{path}' ===")
    f = open(path, "w", encoding="utf-8")
    try:
        yield f          # передаємо файл у блок with
    except OSError as exc:
        print(f"  [ПОМИЛКА] Запис не вдався: {exc}")
        raise
    finally:
        f.close()
        # finally тут виконує ту саму роль, що й явний try/finally,
        # але логіка схована всередині менеджера
        print(f"  [FINALLY] Файл '{path}' закрито автоматично.")


def demo_context_manager(path: str) -> None:
    """Демонструє власний контекстний менеджер.

    Args:
        path: Шлях для збереження тестового файлу.
    """
    with managed_file_writer(path) as f:
        f.write("рядок 1\nрядок 2\n")
    print(f"  [УСПІХ] Дані записано у '{path}'.")


# ─────────────────────────────────────────────
# Точка входу
# ─────────────────────────────────────────────
if __name__ == "__main__":
    import tempfile, os

    # --- Сценарій 1: успішний шлях ---
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt",
                                     delete=False, encoding="utf-8") as tmp:
        tmp.write("10\n20\n30\n")
        tmp_name = tmp.name

    scenario_1_basic(tmp_name)          # ✓ успіх
    scenario_1_basic("not_exists.txt")  # ✗ FileNotFoundError
    os.unlink(tmp_name)

    # --- Сценарій 2: успішний і помилковий ---
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json",
                                     delete=False, encoding="utf-8") as tmp:
        json.dump({"host": "localhost", "port": 8080}, tmp)
        json_name = tmp.name

    scenario_2_full(json_name)          # ✓ успіх
    scenario_2_full("missing.json")     # ✗ FileNotFoundError
    os.unlink(json_name)

    # --- Сценарій 3: числовий ввід ---
    scenario_3_multi_except("4")        # ✓ успіх
    scenario_3_multi_except("0")        # ✗ ZeroDivisionError
    scenario_3_multi_except("abc")      # ✗ ValueError

    # --- Контекстний менеджер ---
    demo_context_manager("output_demo.txt")
    os.unlink("output_demo.txt")
