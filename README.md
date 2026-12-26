# Fashion Studio ETL Pipeline

A Python ETL pipeline that scrapes product data from [Fashion Studio](https://fashion-studio.dicoding.dev/), cleans it, and loads it into a CSV file, Google Sheets and PostgreSQL. Built as a Dicoding course project.

## What it does

1. **Extract:** follows the product pages and collects title, price, rating, colors, size and gender, plus a scrape timestamp.
2. **Transform:** removes invalid rows, missing values and duplicates, converts prices from USD to IDR at a fixed rate of 16,000, converts ratings and color counts to numbers, and formats timestamps.
3. **Load:** writes the result to
   - `Products.csv`
   - Google Sheets, starting at `Sheet1!A1`
   - the PostgreSQL table `Data_Produk`, which is **replaced** on every run

## Structure

```
main.py              Runs the pipeline
utils/
  extract.py         Scraping
  transform.py       Cleaning
  load_csv.py        CSV output
  load_gsheets.py    Google Sheets output
  load_pgsql.py      PostgreSQL output
tests/               Unit tests (pytest)
Products.csv         Output of an earlier run
.env.example         Template for the required settings
```

## Setup

Create a virtual environment and install the packages the code uses:

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install pandas requests beautifulsoup4 google-api-python-client google-auth sqlalchemy psycopg2-binary pytest pytest-cov
```

`requirements.txt` is a full export of the original Windows Conda environment. It contains local file paths, so it is not expected to install on other machines.

You also need a PostgreSQL database and a Google service account key (JSON) with edit access to the target spreadsheet.

### Environment variables

| Variable | Value |
| --- | --- |
| `POSTGRES_CONNECTION_STRING` | SQLAlchemy URL of the database |
| `GOOGLE_SPREADSHEET_ID` | ID in the spreadsheet URL, between `/d/` and `/edit` |
| `GOOGLE_CREDENTIALS_FILE` | Path to the service account JSON file |

The program does not read `.env` by itself, so export the variables first.

Linux, macOS or Git Bash:

```bash
cp .env.example .env           # then fill in your values
set -a; source .env; set +a
```

PowerShell:

```powershell
$env:POSTGRES_CONNECTION_STRING = "postgresql+psycopg2://USER:PASSWORD@localhost:5432/DATABASE"
$env:GOOGLE_SPREADSHEET_ID = "your-spreadsheet-id"
$env:GOOGLE_CREDENTIALS_FILE = "path/to/service-account.json"
```

Keep `.env` and the JSON key out of version control. Both are covered by `.gitignore`.

## Run

```bash
python main.py
```

If a variable is missing, the program stops before scraping and names it.

## Tests

The tests mock web requests, Google Sheets and PostgreSQL, so they need no credentials.

```bash
python -m pytest tests -v
python -m pytest tests -v --cov --cov-report=html   # coverage report in htmlcov/
```
