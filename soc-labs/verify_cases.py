"""Verify expected findings from the portfolio's synthetic CSV fixtures."""
import csv
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


def read_rows(name):
    with (DATA_DIR / name).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def verify_identity():
    failures = defaultdict(dict)
    matches = []
    for row in sorted(read_rows("identity.csv"), key=lambda row: row["ts"]):
        accounts = failures[row["ip"]]
        account = row["account"]
        if row["result"] == "failure":
            accounts[account] = row["ts"]
        elif len(accounts) >= 3 and account in accounts and row["ts"] > accounts[account]:
            matches.append((row["ip"], account))
    assert matches == [("198.51.100.10", "blair")], matches
    print("Identity: correlated success for blair after three distinct failures.")


def verify_endpoint():
    rows = read_rows("endpoint.csv")
    flagged_hosts = {row["host"] for row in rows if row["alert"] == "suspicious_chain"}
    assert flagged_hosts == {"LAB-WS01"}, flagged_hosts
    assert any(row["host"] == "LAB-WS01" and row["process"] == "curl.exe" for row in rows)
    print("Endpoint: LAB-WS01 flagged, with later curl telemetry to investigate.")


def verify_telemetry():
    clock = datetime.fromisoformat("2026-01-05T12:10:00Z")
    earliest = clock - timedelta(minutes=15)
    received = {
        row["source"]
        for row in read_rows("telemetry.csv")
        if earliest <= datetime.fromisoformat(row["ts"]) <= clock
    }
    missing = {row["source"] for row in read_rows("inventory.csv")} - received
    assert missing == {"endpoint-collector", "cloud-audit"}, missing
    print("Telemetry: endpoint-collector and cloud-audit failed freshness validation.")


if __name__ == "__main__":
    verify_identity()
    verify_endpoint()
    verify_telemetry()
