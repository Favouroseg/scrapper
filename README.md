# Job Scraper API

A Python-based job scraper with a REST API built with FastAPI. Automatically scrapes job listings every hour and serves them via API endpoints.

## Features

- Scrapes job listings from a live site on a scheduled interval
- Filters jobs by keyword (e.g. "python", "remote", "engineer")
- REST API with interactive docs via Swagger UI
- Auto-runs every 1 hour using APScheduler
- Exports data to CSV

## Tech Stack

- Python
- FastAPI
- BeautifulSoup4
- APScheduler
- Pandas
- Uvicorn

## Getting Started

### 1. Clone the repo

git clone https://github.com/Favouroseg/scraper.git
cd scraper

### 2. Install dependencies

uv sync

### 3. Run the server

py main.py

### 4. Open the docs

Visit http://localhost:8000/docs in your browser.

## API Endpoints

| Method | Endpoint  | Description                        |
|--------|-----------|------------------------------------|
| GET    | /         | Health check                       |
| GET    | /scrape   | Trigger a manual scrape            |
| GET    | /jobs     | Return all saved jobs              |
| GET    | /status   | Check scheduler status             |

### Filtering by keyword

GET /jobs?interest=python
GET /scrape?interest=engineer

## Data Fields

Each job entry contains:

- **Job Title**
- **Company**
- **Location**
- **Link**

## Project Structure

scraper/
├── main.py            # FastAPI app, endpoints, scheduler
├── Job_scrapper.py    # Scraping logic
├── jobs.csv           # Saved job data
├── pyproject.toml     # Dependencies
└── README.md

## Author

Favour Oseghale — [@Favouroseg](https://github.com/Favouroseg)
