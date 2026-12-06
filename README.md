# UptimeWatch 🚀

A Python-based website uptime monitoring tool built as part of the SkillMe DevOps internship task.

UptimeWatch checks website availability, measures response times, records monitoring history, and automates monitoring through GitHub Actions.

## Features

- Reads website URLs from `sites.txt`.
- Reports website status (`UP` or `DOWN`).
- Tracks HTTP status codes and response times.
- Handles connection errors and request timeouts.
- Saves monitoring results in JSON format.
- Maintains persistent monitoring history.
- Configurable request timeout and logging level through environment variables.
- Dockerized application using Docker.
- Docker Compose support.
- Automated unit testing with Pytest.
- CI pipeline using GitHub Actions.
- Scheduled monitoring every 30 minutes.
- Automatically commits monitoring results to the GitHub repository.

## Tech Stack

- Python 3.12
- Requests
- Pytest
- Docker
- Docker Compose
- Git & GitHub
- GitHub Actions
- Linux

## Project Architecture

```text
                    UptimeWatch
                         |
                         v
                    sites.txt
                         |
                         v
                    check.py
                         |
             +-----------+-----------+
             |                       |
             v                       v
       Website Checks          HTTP Response
             |                       |
             +-----------+-----------+
                         |
                         v
                  Monitoring Results
                         |
                         v
                  results/history.json
                         |
                         v
                    GitHub Repo
```

## Project Structure

```text
uptime-watch/
│
├── check.py
├── sites.txt
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
│
├── results/
│   └── history.json
│
├── tests/
│   └── test_check.py
│
├── screenshots/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── monitor.yml
│
└── README.md
```

## Requirements

- Python 3.12+
- Docker
- Docker Compose
- Git

## Installation

Clone the repository:

```bash
git clone https://github.com/11abdo1a7med-collab/uptimewatch.git

cd uptimewatch
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Edit `sites.txt` and add one website URL per line.

Example:

```text
https://www.google.com
https://github.com
https://www.python.org
```

Blank lines and lines starting with `#` are ignored.

### Environment Variables

| Variable | Default | Description |
|---|---|---|
| TIMEOUT | 5 | HTTP request timeout in seconds |
| LOG_LEVEL | INFO | Logging level |

## Run Locally

```bash
python check.py
```

UptimeWatch checks all configured websites, displays their status, and saves the results to:

```text
results/history.json
```

## Docker

Build the Docker image:

```bash
docker build -t uptimewatch .
```

Run the container:

```bash
docker compose run --rm uptimewatch
```

Docker Compose uses a persistent volume to preserve monitoring history.

## Testing

Unit tests are implemented using Pytest.

Run the tests:

```bash
python -m pytest -v
```

The tests cover:

- Loading website URLs.
- Successful HTTP responses.
- Failed HTTP responses.
- Connection errors.

## CI Pipeline

GitHub Actions automatically runs the unit tests when:

- Code is pushed to the `main` branch.
- A Pull Request targets the `main` branch.

The CI workflow performs:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation.
4. Automated unit testing.

## Scheduled Monitoring

UptimeWatch uses GitHub Actions to run automated monitoring every 30 minutes.

The scheduled workflow:

1. Checks out the latest repository version.
2. Sets up Python.
3. Installs dependencies.
4. Runs the monitoring application.
5. Saves monitoring results.
6. Commits and pushes updated history to the repository.

The workflow can also be triggered manually using `workflow_dispatch`.

## Exit Codes

| Exit Code | Description |
|---|---|
| 0 | All websites are UP. |
| 1 | At least one website is DOWN, or an execution error occurred. |

Check the exit code on Linux:

```bash
python check.py
echo $?
```

## Example Output

```text
WEBSITE                 | STATUS | HTTP | RESPONSE TIME
------------------------+--------+------+--------------
https://www.google.com  | UP     | 200  | 120.00 ms
https://example.invalid | DOWN   | N/A  | 10.00 ms

Summary: 1 UP, 1 DOWN
```

*The actual status codes and response times depend on network conditions and website availability.*

## Screenshots

Screenshots demonstrating application output and GitHub Actions execution are available in the `screenshots/` directory.

## GitHub Repository

[UptimeWatch - GitHub](https://github.com/11abdo1a7med-collab/uptimewatch)

## Project Status

- [x] Week 1: Python Uptime Checker.
- [x] Week 2: Docker & Docker Compose.
- [x] Week 3: Pytest, GitHub Actions CI & Scheduled Monitoring.