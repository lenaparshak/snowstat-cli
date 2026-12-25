"""Класс Dataset — анализатор числовых данных с магическими методами и classmethod."""
import json
from pathlib import Path
from statistics import mean, median, stdev, variance
from typing import Dict, Iterator, List

class Dataset:
    """Набор числовых значений с расчётом статистик."""

    def __init__(self, values: List[float]) -> None:
        self._values: List[float] = [float(v) for v in values]

    def __len__(self) -> int:
        """Возвращает количество элементов."""
        return len(self._values)

    def __str__(self) -> str:
        """Строковое представление датасета."""
        if not self._values:
            return "Dataset(пусто)"
        return f"Dataset(n={len(self._values)}, mean={self.stats()['mean']:.2f})"

    def __repr__(self) -> str:
        return f"Dataset({self._values!r})"

    def __iter__(self) -> Iterator[float]:
        """Итератор по значениям."""
        return iter(self._values)

    def __getitem__(self, index):
        """Доступ по индексу или срезу."""
        return self._values[index]

    def __call__(self) -> Dict[str, float]:
        """При вызове объекта возвращает словарь статистик."""
        return self.stats()

    def stats(self) -> Dict[str, float]:
        """Считает основные статистики (устойчиво к пустому списку и n=1)."""
        n = len(self._values)
        if n == 0:
            return {
                "count": 0.0,
                "mean": 0.0,
                "median": 0.0,
                "variance": 0.0,
                "stdev": 0.0,
                "min": 0.0,
                "max": 0.0,
                "range": 0.0,
            }
        var_val = variance(self._values) if n > 1 else 0.0
        std_val = stdev(self._values) if n > 1 else 0.0
        mn, mx = min(self._values), max(self._values)
        return {
            "count": float(n),
            "mean": mean(self._values),
            "median": median(self._values),
            "variance": var_val,
            "stdev": std_val,
            "min": mn,
            "max": mx,
            "range": mx - mn,
        }

    @classmethod
    def from_file(cls, path: Path) -> "Dataset":
        """Альтернативный конструктор: читает .txt или .json файл."""
        path = Path(path)
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() == ".json":
            raw = json.loads(text)
            if isinstance(raw, list) and raw and isinstance(raw[0], dict):
                values = [float(item["value"]) for item in raw]
            else:
                values = [float(x) for x in raw]
            return cls(values)
        values = cls._parse_text(text)
        return cls(values)

    @classmethod
    def from_string(cls, text: str) -> "Dataset":
        """Альтернативный конструктор: парсит числа из строки."""
        return cls(cls._parse_text(text))

    @staticmethod
    def _parse_text(text: str) -> List[float]:
        cleaned = text.replace(",", " ").replace(";", " ")
        tokens = cleaned.split()
        return [float(tok) for tok in tokens]