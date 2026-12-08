# UptimeWatch 🚀
### Website Uptime Monitoring & Status Dashboard

UptimeWatch is a Python-based website monitoring tool that checks website availability, measures response times, stores monitoring history, and automates checks using GitHub Actions.

The project was developed as part of the **SkillMe DevOps Internship**, applying practical DevOps concepts such as containerization, automated testing, CI/CD, scheduled monitoring, and status-page deployment.

## 🌐 Live Status Page

**[View UptimeWatch Status Dashboard](https://11abdo1a7med-collab.github.io/uptimewatch/)**

The dashboard displays:
- Total monitored websites.
- Currently operational websites.
- Websites that are down.
- Uptime percentage over the last 24 hours.
- Last check timestamp.
- Number of checks recorded during the last 24 hours.

## ✨ Features

### Website Monitoring
- Reads website URLs from `sites.txt`.
- Checks each website using HTTP requests.
- Reports website status as `UP` or `DOWN`.
- Records HTTP status codes.
- Measures response time in milliseconds.
- Treats HTTP status codes `400` and above as `DOWN`.
- Handles connection errors and request timeouts.
- Continues checking the remaining websites if one check fails.

### Monitoring History
- Saves monitoring results in JSON format.
- Stores timestamps, website status, HTTP status codes, and response times.
- Maintains historical monitoring records in `results/history.json`.

### Docker
- Dockerfile for building the application image.
- Docker Compose support.
- Persistent Docker volume for monitoring history.
- Configurable timeout and logging level through environment variables.

### Automated Testing & CI/CD
- Unit tests using Pytest.
- GitHub Actions CI workflow.
- Automated tests on pushes and pull requests targeting `main`.

### Scheduled Monitoring
- GitHub Actions runs monitoring every 30 minutes.
- Supports manual execution through `workflow_dispatch`.
- Automatically commits updated monitoring history to the repository.

### Status Dashboard
- Generates an HTML status page using Python.
- Displays website availability and uptime statistics.
- Uses visual indicators for `UP` and `DOWN` statuses.
- Deploys the generated page using GitHub Pages.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Monitoring application |
| Requests | HTTP requests and website checks |
| Pytest | Unit testing |
| Docker | Application containerization |
| Docker Compose | Container management |
| Git & GitHub | Version control and source code management |
| GitHub Actions | CI and scheduled monitoring |
| GitHub Pages | Status dashboard hosting |
| HTML & CSS | Dashboard interface |
| Linux | Development environment |

## 🏗️ Project Architecture

```text
                    ┌──────────────────┐
                    │     sites.txt    │
                    │  Website URLs    │
                    └────────┬─────────┘
                             │
                             ▼
                    ┌──────────────────┐
                    │     check.py     │
                    │ Python Monitor   │
                    └────────┬─────────┘
                             │
                  ┌──────────┴──────────┐
                  │                     │
                  ▼                     ▼
          ┌──────────────┐     ┌─────────────────┐
          │ HTTP Checks  │     │ Error Handling  │
          │ UP / DOWN    │     │ Timeouts        │
          └──────┬───────┘     └────────┬────────┘
                 │                      │
                 └──────────┬───────────┘
                            │
                            ▼
                  ┌──────────────────┐
                  │ Monitoring Data  │
                  └────────┬─────────┘
                           │
                           ▼
                  ┌──────────────────┐
                  │ history.json     │
                  │ Monitoring Logs  │
                  └────────┬─────────┘
                           │
              ┌────────────┴────────────┐
              │                         │
              ▼                         ▼
     ┌─────────────────┐       ┌─────────────────┐
     │ GitHub Actions  │       │  build_page.py  │
     │ Scheduled Check │       │ HTML Generator  │
     └────────┬────────┘       └────────┬────────┘
              │                         │
              ▼                         ▼
     ┌─────────────────┐       ┌─────────────────┐
     │ GitHub Repo     │       │   site/         │
     │ Updated History │       │   index.html    │
     └─────────────────┘       └────────┬────────┘
                                        │
                                        ▼
                               ┌─────────────────┐
                               │  GitHub Pages   │
                               │  Status Page    │
                               └─────────────────┘
```

## 📁 Project Structure

```text
uptimewatch/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       ├── monitor.yml
│       └── pages.yml
│
├── results/
│   └── history.json
│
├── screenshots/
│
├── site/
│   └── index.html
│
├── tests/
│   └── test_check.py
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── sites.txt
├── check.py
├── build_page.py
└── README.md
```

## ⚙️ Requirements

Before running the project, make sure you have:

- Python 3.12+
- Docker
- Docker Compose
- Git

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/11abdo1a7med-collab/uptimewatch.git

cd uptimewatch
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Websites

Edit `sites.txt` and add one URL per line.

Example:

```text
https://www.google.com
https://github.com
https://www.python.org
```

Blank lines and lines starting with `#` are ignored.

## ▶️ Running the Application

Run the monitoring script:

```bash
python check.py
```

The application will:
1. Load URLs from `sites.txt`.
2. Check website availability.
3. Display status, HTTP code, and response time.
4. Save the results to `results/history.json`.

## 🐳 Running with Docker

### Build the Docker Image

```bash
docker build -t uptimewatch .
```

### Create the Persistent Volume

The Docker Compose configuration uses an external volume.

Create it before the first run:

```bash
docker volume create uptimewatch-data
```

### Run the Application

```bash
docker compose run --rm uptimewatch
```

The persistent volume stores monitoring history at:

```text
/app/results
```

## 🔧 Configuration

UptimeWatch supports the following environment variables:

| Variable | Default | Description |
|---|---|---|
| `TIMEOUT` | `5` | HTTP request timeout in seconds |
| `LOG_LEVEL` | `INFO` | Application logging level |

You can override the defaults when running Docker Compose:

```bash
TIMEOUT=10 LOG_LEVEL=DEBUG docker compose run --rm uptimewatch
```

## 🧪 Testing

The project uses Pytest for automated unit testing.

Run the tests:

```bash
python -m pytest -v
```

The tests cover monitoring functionality, including:
- Loading website URLs.
- Successful HTTP responses.
- Failed HTTP responses.
- Connection errors.

## 🔄 GitHub Actions Workflows

### 1. Continuous Integration — `ci.yml`

Triggered by:
- Pushes to the `main` branch.
- Pull requests targeting the `main` branch.

Pipeline steps:
1. Checkout repository.
2. Set up Python 3.12.
3. Install dependencies.
4. Run automated tests using Pytest.

### 2. Scheduled Monitoring — `monitor.yml`

Runs automatically every 30 minutes.

Pipeline steps:
1. Checkout the repository.
2. Set up Python.
3. Install dependencies.
4. Run `check.py`.
5. Save updated monitoring history.
6. Commit and push changes to the repository.

The workflow also supports manual execution through GitHub Actions.

### 3. Status Page Deployment — `pages.yml`

Deploys the status dashboard using GitHub Pages.

Pipeline steps:
1. Checkout repository.
2. Set up Python.
3. Run `build_page.py`.
4. Upload the generated `site/` directory.
5. Deploy the website to GitHub Pages.

The workflow runs on pushes to `main` and can also be triggered manually.

**Note:** The scheduled monitoring workflow pushes history using `GITHUB_TOKEN`. GitHub does not automatically trigger another workflow from that token-based push. Therefore, the Pages workflow may need to be triggered separately for the dashboard to reflect the latest scheduled results.

## 📊 Example Output

```text
WEBSITE                 | STATUS | HTTP | RESPONSE TIME
------------------------+--------+------+--------------
https://www.google.com  | UP     | 200  | 120.00 ms
https://github.com      | UP     | 200  | 150.00 ms
https://example.invalid | DOWN   | N/A  | 10.00 ms

Summary: 2 UP, 1 DOWN
```

Actual status codes and response times depend on network conditions and website availability.

## 📈 Uptime Calculation

The status dashboard calculates uptime for each website using monitoring records from the last 24 hours.

```text
Uptime (%) = (Successful Checks / Total Checks) × 100
```

A check is considered successful when the website status is `UP`.

## 🚦 Exit Codes

| Exit Code | Description |
|---|---|
| `0` | All monitored websites are UP. |
| `1` | At least one website is DOWN, or an execution error occurred. |

To check the exit code:

```bash
python check.py

echo $?
```


## 🎯 Project Progress

- [x] Week 1 — Python Website Uptime Checker.
- [x] Week 2 — Docker & Docker Compose.
- [x] Week 3 — Pytest, GitHub Actions CI & Scheduled Monitoring.
- [x] Status Dashboard — HTML Status Page & GitHub Pages Deployment.
- [ ] Discord Notifications — Status-change alerts.

## 🔗 Project Links

- **GitHub Repository:** [UptimeWatch](https://github.com/11abdo1a7med-collab/uptimewatch)
- **Live Status Dashboard:** [UptimeWatch Status Page](https://11abdo1a7med-collab.github.io/uptimewatch/)

---

**Developed as part of the SkillMe DevOps Internship.**