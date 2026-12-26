import os

from utils import *

REQUIRED_ENV_VARS = (
    'POSTGRES_CONNECTION_STRING',
    'GOOGLE_SPREADSHEET_ID',
    'GOOGLE_CREDENTIALS_FILE',
)

def load_settings():
    """
    Read the required settings from environment variables.

    Returns:
        dict: Setting values keyed by variable name.

    Raises:
        SystemExit: If one or more variables are missing or empty.
    """
    missing = [name for name in REQUIRED_ENV_VARS if not os.environ.get(name)]
    if missing:
        raise SystemExit(
            f"Missing environment variable(s): {', '.join(missing)}. "
            "See .env.example and README.md."
        )
    return {name: os.environ[name] for name in REQUIRED_ENV_VARS}

def main():
    settings = load_settings()
    BASE_URL = 'https://fashion-studio.dicoding.dev/'
    data = scrape_product(BASE_URL, delay=0)
    df = clean_data_pipeline(data)
    load_to_csv(df, 'Products.csv')
    
    load_to_gsheet(df=df, spreadsheet_id=settings['GOOGLE_SPREADSHEET_ID'],
                   range_name='Sheet1!A1',
                   credential_file=settings['GOOGLE_CREDENTIALS_FILE'])
    
    load_to_pgrsql(
    df=df,
    connection_string=settings['POSTGRES_CONNECTION_STRING']
    
)

    
if __name__ == '__main__':
    main()
