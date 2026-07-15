import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.is_file(), "missing /app/report.json"
    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_report_schema():
    """Success criterion 1: report.json is valid JSON with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests():
    """Success criterion 2: total_requests is the integer count of log requests."""
    value = load_report()["total_requests"]
    assert type(value) is int, "total_requests must be an integer"
    assert value == 6


def test_unique_ips():
    """Success criterion 3: unique_ips is the integer count of distinct clients."""
    value = load_report()["unique_ips"]
    assert type(value) is int, "unique_ips must be an integer"
    assert value == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    value = load_report()["top_path"]
    assert type(value) is str, "top_path must be a string"
    assert value == "/index.html"
