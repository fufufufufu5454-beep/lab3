# Python Lab — Обробка виключень, пакети та документування

## Структура проекту
```
python_lab/
├── task1_exceptions.py            # Завдання 1: try/except/else/finally + контекстний менеджер
├── task2_custom_exceptions.py     # Завдання 2: ієрархія виключень + ланцюжки
├── task3_packages.py              # Завдання 3: пакет, модулі, форми імпорту
├── task4_documentation.py         # Завдання 4: docstrings, анотації типів, інтроспекція
├── exceptions_pkg/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── errors.py              # AppError, ValidationError, ResourceAccessError, BusinessLogicError
│   └── handlers/
│       ├── __init__.py
│       └── user_service.py        # register_user, get_profile_from_file
├── utils_pkg/
│   ├── __init__.py
│   └── helpers/
│       ├── __init__.py
│       └── formatters.py          # format_error_report, format_user_table
└── requirements.txt
```

## Запуск

```bash
# З кореневої директорії python_lab/

python task1_exceptions.py
python task2_custom_exceptions.py
python task3_packages.py
python task4_documentation.py
```

## Вимоги
- Python 3.10+
- Сторонніх бібліотек немає (тільки стандартна бібліотека)
