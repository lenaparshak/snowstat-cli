"""Тесты конвейера Pipeline, декораторов, логирования и CLI."""
import logging
from pathlib import Path
import pytest

from src.snowstat import (
    Dataset,
    Pipeline,
    cache_result,
    count_calls,
    create_range_filter,
    log_calls,
    measure_time,
)
from src.snowstat.logger import setup_logging
from main import main

def test_pipeline_process_and_magic():
    pipe = Pipeline([create_range_filter(0.0, 10.0)])
    assert len(pipe) == 1
    assert list(pipe) == [create_range_filter(0.0, 10.0)] or len(list(pipe)) == 1
    assert "Pipeline" in str(pipe)
    assert pipe([-5.0, 5.0, 15.0]) == [5.0]
    assert pipe(Dataset([1.0, 20.0])) == [1.0]

def test_decorators():
    @count_calls
    @log_calls
    @measure_time
    def double(x):
        return x * 2

    assert double(3) == 6
    assert double(4) == 8
    assert double.calls == 2

    calls = {"n": 0}

    @cache_result
    def heavy(x):
        calls["n"] += 1
        return x * 10

    assert heavy(2) == 20
    assert heavy(2) == 20
    assert calls["n"] == 1

def test_setup_logging_creates_file(tmp_path):
    log_path = tmp_path / "test.log"
    setup_logging(verbose=True, log_file=log_path)
    logging.getLogger("test_snow").info("Привет, снежинки!")
    assert log_path.exists()
    assert "Привет" in log_path.read_text(encoding="utf-8")

def test_cli_missing_file_returns_2(tmp_path):
    code = main(["-i", str(tmp_path / "no.txt"), "-m", "stats"])
    assert code == 2

def test_cli_bad_data_returns_3(tmp_path):
    bad = tmp_path / "bad.txt"
    bad.write_text("abc", encoding="utf-8")
    code = main(["-i", str(bad), "-m", "process"])
    assert code == 3

def test_cli_all_modes_and_output(tmp_path):
    src = tmp_path / "in.txt"
    src.write_text("12.5\n15.3\n14.8\n100.0\n13.9\n", encoding="utf-8")
    out = tmp_path / "out.txt"
    out_json = tmp_path / "stats.json"

    assert main(["-i", str(src), "-m", "process", "--min-value", "10", "--max-value", "20", "-o", str(out)]) == 0
    assert out.exists()

    assert main(["-i", str(src), "-m", "analyze", "--outlier-threshold", "50", "-o", str(out_json)]) == 0
    assert out_json.exists()

    assert main(["-i", str(src), "-m", "stats", "-v", "-o", str(out_json)]) == 0