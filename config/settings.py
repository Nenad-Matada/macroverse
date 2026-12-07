from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = ROOT_DIR / "data" / "raw"
PROCESSED_DATA_DIR = ROOT_DIR / "data" / "processed"
CACHE_DIR = ROOT_DIR / "data" / "cache"

START_DATE = "2000-01-01"

FRED_SERIES = {
    "cpi": "CPIAUCSL",
    "unemployment": "UNRATE",
    "federal_funds_rate": "FEDFUNDS",
    "real_gdp": "GDPC1",
    "treasury_2y": "DGS2",
    "treasury_10y": "DGS10",
    "industrial_production": "INDPRO"
}

MARKET_TICKERS = {
    "sp500": "SPY",
    "treasury_bonds": "TLT",
    "gold": "GLD",
    "oil": "USO",
    "us_dollar": "UUP"
}