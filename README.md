# Case Data Extraction

Pulls case data from a REST API and stores it locally as JSON.

## Stack
- Python 3.11
- requests
- python-dotenv

## Setup
```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python fetch_cases.py
```

## Output
Saves fetched data to `output/cases.json`