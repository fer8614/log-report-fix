import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists_and_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found"
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report.json root must be a JSON object"


def test_total_requests():
    """Criterion 2: total_requests matches the actual number of log entries."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == 6, (
        f"expected total_requests=6, got {data.get('total_requests')}"
    )


def test_unique_ips():
    """Criterion 3: unique_ips matches the actual number of distinct source IPs."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')}"
    )


def test_top_path():
    """Criterion 4: top_path is the path with the highest request count."""
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {data.get('top_path')}"
    )
