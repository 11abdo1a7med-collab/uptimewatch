import json
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from html import escape

BASE_DIR = Path(__file__).resolve().parent

HISTORY_FILE = BASE_DIR / "results" / "history.json"
OUTPUT_FILE = BASE_DIR / "site" / "index.html"


def load_history():
    if not HISTORY_FILE.exists():
        return []

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def calculate_stats(history):
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=24)

    sites = defaultdict(list)

    for record in history:
        checked_at = datetime.fromisoformat(
            record["checked_at"]
        )

        if checked_at >= cutoff:
            sites[record["url"]].append(record)

    results = []

    for url, records in sites.items():
        records.sort(
            key=lambda item: item["checked_at"]
        )

        latest = records[-1]

        total = len(records)
        up_count = sum(
            item["status"] == "UP"
            for item in records
        )

        uptime = (up_count / total) * 100

        results.append({
            "url": url,
            "status": latest["status"],
            "last_check": latest["checked_at"],
            "uptime": round(uptime, 2),
            "checks": total,
        })

    return results


def generate_html(sites):

    total = len(sites)
    up = sum(site["status"] == "UP" for site in sites)
    down = total - up

    rows = ""

    for site in sites:
        status = site["status"]

        status_class = (
            "up" if status == "UP" else "down"
        )

        rows += f"""
        <tr>
            <td>
                <a href="{escape(site['url'], quote=True)}">
                    {escape(site['url'])}
                </a>
            </td>

            <td>
                <span class="badge {status_class}">
                    {status}
                </span>
            </td>

            <td>{site['uptime']}%</td>

            <td>{escape(site['last_check'])}</td>

            <td>{site['checks']}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="en">

    <head>
        <meta charset="UTF-8">
        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>UptimeWatch Status Page</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f9;
                margin: 0;
                padding: 40px 20px;
                color: #222;
            }}

            .container {{
                max-width: 1000px;
                margin: auto;
            }}

            h1 {{
                text-align: center;
                color: #172554;
            }}

            .summary {{
                display: flex;
                gap: 15px;
                margin: 30px 0;
            }}

            .card {{
                background: white;
                padding: 20px;
                flex: 1;
                text-align: center;
                border-radius: 10px;
            }}

            .badge {{
                padding: 6px 12px;
                border-radius: 20px;
                color: white;
                font-weight: bold;
            }}

            .up {{
                background: #16a34a;
            }}

            .down {{
                background: #dc2626;
            }}

            table {{
                width: 100%;
                background: white;
                border-collapse: collapse;
                border-radius: 10px;
                overflow: hidden;
            }}

            th, td {{
                padding: 15px;
                text-align: left;
                border-bottom: 1px solid #eee;
            }}

            th {{
                background: #172554;
                color: white;
            }}

            a {{
                color: #2563eb;
                text-decoration: none;
            }}

            footer {{
                text-align: center;
                margin-top: 30px;
                color: #777;
            }}

            @media (max-width: 650px) {{
                .summary {{
                    flex-direction: column;
                }}

                table {{
                    font-size: 12px;
                }}

                th, td {{
                    padding: 8px;
                }}
            }}
        </style>
    </head>

    <body>

        <div class="container">

            <h1>UptimeWatch 🚀</h1>

            <p style="text-align:center">
                Website Monitoring & Status Dashboard
            </p>

            <div class="summary">

                <div class="card">
                    <h2>{total}</h2>
                    Total Websites
                </div>

                <div class="card">
                    <h2 style="color:green">{up}</h2>
                    Operational
                </div>

                <div class="card">
                    <h2 style="color:red">{down}</h2>
                    Down
                </div>

            </div>

            <h2>Website Status</h2>

            <table>
                <thead>
                    <tr>
                        <th>Website</th>
                        <th>Status</th>
                        <th>Uptime (24h)</th>
                        <th>Last Check</th>
                        <th>Checks</th>
                    </tr>
                </thead>

                <tbody>
                    {rows}
                </tbody>
            </table>

            <footer>
                Generated automatically by UptimeWatch
            </footer>

        </div>

    </body>
    </html>
    """

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_FILE.write_text(
        html,
        encoding="utf-8"
    )

    print(f"Status page generated: {OUTPUT_FILE}")


def main():
    history = load_history()

    if not history:
        print("No monitoring history found.")
        return

    sites = calculate_stats(history)

    generate_html(sites)


if __name__ == "__main__":
    main()