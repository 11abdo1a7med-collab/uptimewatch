import logging
import os
import time
from pathlib import Path
from urllib.parse import urlparse

import requests
from prometheus_client import Counter, Gauge, Histogram, start_http_server


logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("uptimewatch-exporter")

SITES_FILE = Path(os.getenv("SITES_FILE", "/app/sites.txt"))
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL_SECONDS", "60"))
REQUEST_TIMEOUT = float(os.getenv("REQUEST_TIMEOUT_SECONDS", "10"))
METRICS_PORT = int(os.getenv("METRICS_PORT", "8000"))

# 1 = UP, 0 = DOWN
SITE_UP = Gauge(
    "uptimewatch_site_up",
    "Whether the latest HTTP check for a site succeeded (1=UP, 0=DOWN).",
    ["site"],
)

CHECK_DURATION = Histogram(
    "uptimewatch_check_duration_seconds",
    "Duration of HTTP checks in seconds.",
    ["site"],
    buckets=(0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10, 20, 30),
)

CHECKS_TOTAL = Counter(
    "uptimewatch_checks_total",
    "Total number of website checks.",
    ["site", "result"],
)

LAST_CHECK = Gauge(
    "uptimewatch_last_check_timestamp_seconds",
    "Unix timestamp of the latest check for a site.",
    ["site"],
)

SITES_LOADED = Gauge(
    "uptimewatch_sites_loaded",
    "Number of valid sites loaded from sites.txt.",
)


def load_sites():
    if not SITES_FILE.exists():
        logger.error("Sites file does not exist: %s", SITES_FILE)
        SITES_LOADED.set(0)
        return []

    sites = []

    for line in SITES_FILE.read_text(encoding="utf-8").splitlines():
        url = line.strip()

        if not url or url.startswith("#"):
            continue

        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            logger.warning("Skipping invalid URL: %s", url)
            continue

        sites.append(url)

    SITES_LOADED.set(len(sites))
    return sites


def check_site(session, url):
    started = time.perf_counter()
    result = "DOWN"
    status_code = None

    try:
        response = session.get(
            url,
            timeout=REQUEST_TIMEOUT,
            allow_redirects=True,
        )
        status_code = response.status_code

        # Match UptimeWatch's existing rule: HTTP 400 and above is DOWN.
        if status_code < 400:
            result = "UP"

    except requests.RequestException as exc:
        logger.warning("Check failed for %s: %s", url, exc)

    duration = time.perf_counter() - started
    now = time.time()

    SITE_UP.labels(site=url).set(1 if result == "UP" else 0)
    CHECK_DURATION.labels(site=url).observe(duration)
    CHECKS_TOTAL.labels(site=url, result=result).inc()
    LAST_CHECK.labels(site=url).set(now)

    logger.info(
        "site=%s result=%s status_code=%s duration_seconds=%.3f",
        url,
        result,
        status_code,
        duration,
    )


def main():
    if CHECK_INTERVAL < 1:
        raise ValueError("CHECK_INTERVAL_SECONDS must be at least 1")

    start_http_server(METRICS_PORT)
    logger.info("Prometheus metrics endpoint listening on port %s", METRICS_PORT)
    logger.info("Metrics URL: http://0.0.0.0:%s/metrics", METRICS_PORT)

    session = requests.Session()
    session.headers.update({"User-Agent": "UptimeWatch-Prometheus-Exporter/1.0"})

    while True:
        sites = load_sites()

        if not sites:
            logger.warning("No valid sites found in %s", SITES_FILE)

        for site in sites:
            check_site(session, site)

        logger.info(
            "Check cycle completed. Next cycle in %s seconds.",
            CHECK_INTERVAL,
        )
        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    main()