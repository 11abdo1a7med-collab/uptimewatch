# # UptimeWatch

A simple website uptime monitoring tool built with Python and Docker.

UptimeWatch checks a list of websites, records their HTTP status, measures response time, and saves the monitoring history to a JSON file.

## Features

- Check multiple websites.
- Detect whether a website is UP or DOWN.
- Display HTTP status codes.
- Measure response time in milliseconds.
- Save monitoring results in `history.json`.
- Configure timeout and logging level using environment variables.
- Run locally or inside Docker.
- Use Docker Compose for container management.
- Persist monitoring history using a Docker volume.
- Return an appropriate exit code depending on the monitoring results.

## Project Structure

```text
uptime-watch/
├── check.py
├── sites.txt
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── docker-compose.yml
├── .gitignore
└── README.md
## Output

![UptimeWatch Output](screenshots/output.png)
