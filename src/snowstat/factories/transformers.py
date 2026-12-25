"""Фабрики-замыкания для фильтрации и нормализации числовых рядов."""
from typing import Callable, List
from statistics import median

def create_outlier_filter(threshold: float) -> Callable[[List[float]], List[float]]:
    """Создаёт фильтр выбросов («снежинок») по медиане."""
    def filter_outliers(data: List[float]) -> List[float]:
        if not data:
            return []
        center = median(data)
        return [x for x in data if abs(x - center) <= threshold]
    return filter_outliers

def create_normalizer(method: str = "minmax") -> Callable[[List[float]], List[float]]:
    """Создаёт преобразователь масштаба («выравнивание сугробов»).

    Поддерживает методы 'minmax' и 'zscore'.
    """
    def normalizer(data: List[float]) -> List[float]:
        if not data:
            return []
        if method == "minmax":
            mn, mx = min(data), max(data)
            if mx == mn:
                return list(data)
            return [(x - mn) / (mx - mn) for x in data]
        if method == "zscore":
            n = len(data)
            mean_val = sum(data) / n
            variance = sum((x - mean_val) ** 2 for x in data) / n
            std = variance ** 0.5
            if std == 0:
                return list(data)
            return [(x - mean_val) / std for x in data]
        raise ValueError(f"Неизвестный метод нормализации: {method}")
    return normalizer

def create_range_filter(min_val: float, max_val: float) -> Callable[[List[float]], List[float]]:
    """Создаёт фильтр по диапазону [min_val, max_val]."""
    def filter_range(data: List[float]) -> List[float]:
        return [x for x in data if min_val <= x <= max_val]
    return filter_range

def create_pipeline(transforms: List[Callable]) -> Callable[[List[float]], List[float]]:
    """Создаёт конвейерную функцию последовательного применения преобразований."""
    def pipeline(data: List[float]) -> List[float]:
        result = list(data)
        for transform in transforms:
            result = transform(result)
        return result
    return pipeline