"""Класс Pipeline — конвейер последовательной обработки данных."""
import logging
from typing import Callable, Iterator, List, Union

from src.snowstat.analyzers.analyzer import Dataset

logger = logging.getLogger(__name__)

class Pipeline:
    """Конвейер шагов преобразования числового ряда."""

    def __init__(self, steps: List[Callable]) -> None:
        self._steps = list(steps)

    def __len__(self) -> int:
        return len(self._steps)

    def __iter__(self) -> Iterator[Callable]:
        return iter(self._steps)

    def __str__(self) -> str:
        names = [getattr(s, "__name__", str(s)) for s in self._steps]
        return f"Pipeline(steps={names})"

    def __call__(self, data: Union[List[float], Dataset]) -> List[float]:
        return self.process(data)

    def process(self, data: Union[List[float], Dataset]) -> List[float]:
        """Последовательно применяет шаги конвейера к данным."""
        result: List[float] = list(data)
        logger.debug("Старт конвейера: %d значений, шагов: %d", len(result), len(self._steps))
        for step in self._steps:
            step_name = getattr(step, "__name__", repr(step))
            result = step(result)
            logger.debug("После шага %s осталось %d значений", step_name, len(result))
        return result