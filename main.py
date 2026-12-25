"""CLI-интерфейс SnowStat — калькулятора статистики."""
import argparse
import json
import logging
import sys
from pathlib import Path
from typing import List, Optional

from src.snowstat import (
    Dataset,
    Pipeline,
    create_outlier_filter,
    create_pipeline,
    create_range_filter,
)
from src.snowstat.logger import setup_logging

logger = logging.getLogger(__name__)

def build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="SnowStat — консольный калькулятор статистики (новогодняя версия)"
    )
    parser.add_argument(
        "-i", "--input", type=Path, required=True,
        help="Путь к входному файлу с числами (.txt или .json)"
    )
    parser.add_argument(
        "-o", "--output", type=Path, default=None,
        help="Путь для сохранения результата"
    )
    parser.add_argument(
        "-m", "--mode", choices=["process", "analyze", "stats"], required=True,
        help="Режим работы: process, analyze или stats"
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="Подробный вывод (уровень DEBUG)"
    )
    parser.add_argument(
        "--min-value", type=float, default=None,
        help="Минимальное значение для фильтра диапазона"
    )
    parser.add_argument(
        "--max-value", type=float, default=None,
        help="Максимальное значение для фильтра диапазона"
    )
    parser.add_argument(
        "--outlier-threshold", type=float, default=None,
        help="Порог фильтрации выбросов"
    )
    return parser

def _apply_filters(data: List[float], args: argparse.Namespace) -> List[float]:
    """Применяет фильтры из CLI-аргументов к списку чисел."""
    filters = []
    if args.min_value is not None and args.max_value is not None:
        filters.append(create_range_filter(args.min_value, args.max_value))
    if args.outlier_threshold is not None:
        filters.append(create_outlier_filter(args.outlier_threshold))
    if not filters:
        return data
    pipeline = Pipeline(filters)
    return pipeline.process(data)

def main(argv: Optional[List[str]] = None) -> int:
    """Точка входа CLI. Возвращает код выхода 0/1/2/3."""
    parser = build_parser()
    args = parser.parse_args(argv)
    setup_logging(verbose=args.verbose)
    logger.info("Запуск SnowStat: mode=%s, input=%s", args.mode, args.input)

    if not args.input.exists():
        logger.error("Входной файл не найден: %s", args.input)
        return 2

    try:
        dataset = Dataset.from_file(args.input)
    except (ValueError, json.JSONDecodeError, KeyError) as exc:
        logger.error("Ошибка формата данных: %s", exc)
        return 3
    except OSError as exc:
        logger.error("Ошибка чтения файла: %s", exc)
        return 2

    logger.debug("Загружено значений: %d", len(dataset))

    if args.mode == "process":
        processed = _apply_filters(list(dataset), args)
        logger.info("Режим process: было %d, стало %d", len(dataset), len(processed))
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(
                "\n".join(f"{v:.6g}" for v in processed), encoding="utf-8"
            )
            logger.info("Результат записан в %s", args.output)
        return 0

    if args.mode == "analyze":
        filtered = _apply_filters(list(dataset), args)
        target = Dataset(filtered)
        stats = target()
        for key, val in stats.items():
            logger.info("%s: %.4f", key, val)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(
                json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            logger.info("Статистика записана в %s", args.output)
        return 0

    # mode == "stats"
    filtered = _apply_filters(list(dataset), args)
    stats = Dataset(filtered)()
    logger.info(
        "Краткая сводка: n=%.0f, mean=%.4f, min=%.4f, max=%.4f",
        stats["count"], stats["mean"], stats["min"], stats["max"]
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        logger.info("Сводка записана в %s", args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())