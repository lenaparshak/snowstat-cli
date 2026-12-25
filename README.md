# ❄️ SnowStat (`snowstat-cli`) — новогодний калькулятор статистики

Консольная утилита на Python для загрузки, фильтрации и статистического анализа числовых рядов.
Предметная область №3: **Калькулятор статистических показателей**.

## Возможности
- Загрузка чисел из `.txt` и `.json` через `pathlib`
- Фильтрация по диапазону (`--min-value`, `--max-value`) и удаление выбросов-«снежинок» (`--outlier-threshold`)
- Три режима работы: `process`, `analyze`, `stats`
- Логирование в консоль и файл `data/app.log` (уровни DEBUG/INFO/ERROR, флаг `--verbose`)
- 18 юнит-тестов и покрытие кода ≥ 70%

## Структура проекта
```text
snowstat-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── input.txt
├── examples/
│   └── demo_usage.sh
├── src/
│   └── snowstat/
│       ├── __init__.py
│       ├── logger.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── transformers.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── analyzer.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_analyzers.py
    └── test_pipeline.py

## Автор
- Студентка: **Елена Паршакова**
- Группа: **ИТ-6**
- Репозиторий: https://github.com/lenaparshak/snowstat-cli