import json
import logging
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

BASE_DIR = Path(__file__).resolve().parent
SITES_FILE = BASE_DIR / "sites.txt"
HISTORY_FILE = BASE_DIR / "results" / "history.json"

TIMEOUT = float(os.getenv("TIMEOUT", "5"))

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logger = logging.getLogger("uptimewatch")


def load_sites(file_path: Path) -> list[str]:
    """Load URLs, ignoring blank lines and comments."""
    if not file_path.exists():
        raise FileNotFoundError(f"Sites file not found: {file_path}")

    return [
        line.strip()
        for line in file_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]


def check_site(url: str) -> dict:
    """Check website availability."""
    start = time.perf_counter()

    try:
        response = requests.get(url, timeout=TIMEOUT)
        elapsed_ms = (time.perf_counter() - start) * 1000

        return {
            "url": url,
            "status": "UP" if response.status_code < 400 else "DOWN",
            "status_code": response.status_code,
            "response_time_ms": round(elapsed_ms, 2),
        }

    except requests.exceptions.RequestException as error:
        elapsed_ms = (time.perf_counter() - start) * 1000

        return {
            "url": url,
            "status": "DOWN",
            "status_code": "N/A",
            "response_time_ms": round(elapsed_ms, 2),
            "error": str(error),
        }


def load_history() -> list:
    """Load previous monitoring history."""
    if not HISTORY_FILE.exists():
        return []

    try:
        data = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))

        if not isinstance(data, list):
            raise ValueError("History must contain a JSON list.")

        return data

    except (json.JSONDecodeError, ValueError):
        logger.warning("Invalid history file. Starting a new history.")
        return []


def save_history(results: list[dict]) -> None:
    """Append current results to history."""
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    history = load_history()
    timestamp = datetime.now(timezone.utc).isoformat()

    for result in results:
        history.append({
            "checked_at": timestamp,
            **result,
        })

    temp_file = HISTORY_FILE.with_suffix(".tmp")

    temp_file.write_text(
        json.dumps(history, indent=4),
        encoding="utf-8",
    )

    temp_file.replace(HISTORY_FILE)

    logger.info("Monitoring history saved successfully.")


def print_results(results: list[dict]) -> None:
    """Print monitoring results."""
    headers = ("WEBSITE", "STATUS", "HTTP", "RESPONSE TIME")

    rows = [
        (
            result["url"],
            result["status"],
            str(result["status_code"]),
            f'{result["response_time_ms"]} ms',
        )
        for result in results
    ]

    widths = [
        max(len(headers[i]), *(len(row[i]) for row in rows))
        for i in range(len(headers))
    ]

    def format_row(row):
        return " | ".join(
            value.ljust(widths[i])
            for i, value in enumerate(row)
        )

    print(format_row(headers))
    print("-+-".join("-" * width for width in widths))

    for row in rows:
        print(format_row(row))


def main() -> int:
    if TIMEOUT <= 0:
        logger.error("TIMEOUT must be greater than zero.")
        return 1

    try:
        sites = load_sites(SITES_FILE)

    except (OSError, UnicodeError) as error:
        logger.error("Failed to load sites: %s", error)
        return 1

    if not sites:
        logger.error("sites.txt contains no URLs.")
        return 1

    logger.info(
        "Starting website monitoring for %d sites.",
        len(sites),
    )

    results = [check_site(url) for url in sites]

    for result in results:
        if result["status"] == "DOWN":
            logger.warning(
                "Website DOWN: %s | HTTP: %s",
                result["url"],
                result["status_code"],
            )
        else:
            logger.info(
                "Website UP: %s | HTTP: %s",
                result["url"],
                result["status_code"],
            )

    print_results(results)

    try:
        save_history(results)

    except OSError as error:
        logger.error("Failed to save history: %s", error)
        return 1

    down_count = sum(
        result["status"] == "DOWN"
        for result in results
    )

    up_count = len(results) - down_count

    logger.info(
        "Monitoring completed: %d UP, %d DOWN.",
        up_count,
        down_count,
    )

    print(f"\nSummary: {up_count} UP, {down_count} DOWN")
    print(f"History saved to: {HISTORY_FILE}")

    return 1 if down_count else 0


if __name__ == "__main__":
    raise SystemExit(main())