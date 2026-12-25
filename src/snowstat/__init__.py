"""SnowStat — новогодний калькулятор статистики."""
__version__ = "1.0.0"

from .analyzers.analyzer import Dataset
from .decorators.tools import cache_result, count_calls, log_calls, measure_time
from .factories.transformers import (
    create_normalizer,
    create_outlier_filter,
    create_pipeline,
    create_range_filter,
)
from .pipeline.processor import Pipeline

__all__ = [
    "Dataset",
    "Pipeline",
    "create_outlier_filter",
    "create_normalizer",
    "create_range_filter",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "cache_result",
    "measure_time",
    "__version__",
]