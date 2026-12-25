"""Тесты класса Dataset (магические методы, classmethod, граничные случаи)."""
import json
import pytest

from src.snowstat.analyzers.analyzer import Dataset

def test_magic_methods_non_empty():
    ds = Dataset([10.0, 20.0, 30.0])
    assert len(ds) == 3
    assert list(ds) == [10.0, 20.0, 30.0]
    assert ds[0] == 10.0
    assert "mean=20.00" in str(ds)
    assert "Dataset" in repr(ds)

def test_magic_methods_empty():
    ds = Dataset([])
    assert len(ds) == 0
    assert str(ds) == "Dataset(пусто)"
    stats = ds()
    assert stats["count"] == 0.0
    assert stats["mean"] == 0.0

def test_stats_single_element():
    ds = Dataset([42.0])
    stats = ds()
    assert stats["mean"] == 42.0
    assert stats["variance"] == 0.0
    assert stats["stdev"] == 0.0
    assert stats["range"] == 0.0

def test_from_string():
    ds = Dataset.from_string("1.5; 2.5 3.5")
    assert len(ds) == 3
    assert ds[1] == 2.5

def test_from_file_txt_and_json(tmp_path):
    txt = tmp_path / "vals.txt"
    txt.write_text("10\n20\n30\n", encoding="utf-8")
    assert len(Dataset.from_file(txt)) == 3

    js = tmp_path / "vals.json"
    js.write_text(json.dumps([1.5, 2.5]), encoding="utf-8")
    assert len(Dataset.from_file(js)) == 2

    js_objs = tmp_path / "objs.json"
    js_objs.write_text(json.dumps([{"value": 4.0}, {"value": 6.0}]), encoding="utf-8")
    assert Dataset.from_file(js_objs)[1] == 6.0

def test_from_file_errors(tmp_path):
    with pytest.raises(FileNotFoundError):
        Dataset.from_file(tmp_path / "missing.txt")

    bad = tmp_path / "bad.txt"
    bad.write_text("not_a_number", encoding="utf-8")
    with pytest.raises(ValueError):
        Dataset.from_file(bad)