"""Тесты фабрик-замыканий."""
import pytest

from src.snowstat.factories.transformers import (
    create_normalizer,
    create_outlier_filter,
    create_pipeline,
    create_range_filter,
)

def test_outlier_filter_removes_outlier():
    data = [10.0, 11.0, 10.5, 100.0]
    result = create_outlier_filter(5.0)(data)
    assert 100.0 not in result
    assert len(result) == 3

def test_outlier_filter_empty():
    assert create_outlier_filter(5.0)([]) == []

def test_range_filter_boundaries():
    data = [1.0, 5.0, 10.0, 15.0]
    assert create_range_filter(5.0, 10.0)(data) == [5.0, 10.0]

def test_normalizer_minmax_and_constant():
    assert create_normalizer("minmax")([0.0, 5.0, 10.0]) == [0.0, 0.5, 1.0]
    assert create_normalizer("minmax")([5.0, 5.0]) == [5.0, 5.0]

def test_normalizer_zscore_and_errors():
    res = create_normalizer("zscore")([2.0, 4.0, 6.0])
    assert abs(res[0] + res[2]) < 1e-9
    assert create_normalizer("zscore")([3.0, 3.0]) == [3.0, 3.0]
    with pytest.raises(ValueError):
        create_normalizer("unknown")([1.0, 2.0])

def test_pipeline_combines_filters():
    data = [-100.0, 1.0, 2.0, 3.0, 100.0]
    fn = create_pipeline([create_range_filter(0, 10), create_outlier_filter(2.0)])
    assert fn(data) == [1.0, 2.0, 3.0]