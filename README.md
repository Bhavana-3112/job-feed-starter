# Job Feed Starter

A small Python job search API built using FastAPI. It loads fictional job listings from `data/jobs.json` and supports filtering by city, job title, and fresher eligibility.

## Features

- Normalize city names and aliases.
- Filter jobs by city.
- Search job titles using case-insensitive matching.
- Filter fresher-eligible jobs.
- Remove duplicate job listings.
- Sort results by newest posting date.
- REST API returning JSON responses.

## Setup

Create and activate a virtual environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run Tests

```bash
python -m pytest -q
```

## Run the API

```bash
python -m uvicorn app:app --reload
```

The API runs at:

`http://127.0.0.1:8000`

## API Documentation

Open:

`http://127.0.0.1:8000/docs`

## Endpoint

**GET /jobs**

Supported query parameters:

| Parameter | Description |
|---|---|
| `city` | Filter by city |
| `q` | Search job titles |
| `fresher_only` | Filter fresher jobs (default: true) |

Example:

```text
GET /jobs?city=Pune&q=analyst&fresher_only=true
```

Returns matching job listings as JSON, sorted by newest posting date.

## Project Structure

```text
job-feed-starter/
├── app.py
├── requirements.txt
├── .gitignore
├── ISSUE.md
├── NOTES.md
├── README.md
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
├── data/
│   └── jobs.json
└── tests/
    ├── test_feed.py
    └── test_search.py
```
