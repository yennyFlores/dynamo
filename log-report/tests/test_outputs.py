from pathlib import Path
import json

def test_report_exists():
    """instruction.md: writes output to /app/report.json"""
    assert Path("/app/report.json").exists(), "no report.json found"

def test_total_requests():
    """instruction.md: counts total requests"""
    data = json.load(open("/app/report.json"))
    assert data["total_requests"] == 6

def test_unique_ips():
    """instruction.md: counts unique client IPs"""
    data = json.load(open("/app/report.json"))
    assert data["unique_ips"] == 3

def test_top_path():
    """instruction.md: identifies most popular page"""
    data = json.load(open("/app/report.json"))
    assert data["top_path"] == "/index.html"
