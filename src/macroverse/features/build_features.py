from pathlib import Path

from config.settings import (
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    FRED_SERIES,
    MARKET_TICKERS
)

from macroverse.features.macro_features import (
    load_series,
    calculate_cpi_features,
    calculate_gdp_features,
    calculate_unemployment_features,
    calculate_rate_features,
    calculate_yield_curve
)

from macroverse.features.market_features import (
    build_market_features
)

def build_macro_features():

    output_dir = PROCESSED_DATA_DIR / "macro"
    output_dir.mkdir(parents=True, exist_ok=True)

    # load raw economic series

    cpi = load_series(RAW_DATA_DIR, "cpi")
    gdp = load_series(RAW_DATA_DIR, "real_gdp")

    unemployment = load_series(RAW_DATA_DIR, "unemployment")

    fed_rate = load_series(RAW_DATA_DIR, "federal_funds_rate")

    ten_year = load_series(RAW_DATA_DIR, "treasury_10y")

    two_year = load_series(RAW_DATA_DIR, "treasury_2y")

    # calculating macro features

    macro_features = {
        "inflation": calculate_cpi_features(cpi),
        "gdp": calculate_gdp_features(gdp),
        "unemployment": calculate_unemployment_features(unemployment),
        "interest_rates": calculate_rate_features(fed_rate),
        "yield_curve": calculate_yield_curve(ten_year, two_year)
    }

    # save each feature dataset separately
    for name, df in macro_features.items():

        df.to_csv(output_dir / f"{name}.csv")

        print(f"saved macro feature : {name}")

    print("Macroeconomic feature engineering completed")

def build_all_features():

    print("Building MACROVERSE features....")

    build_macro_features()

    market_out_dir = PROCESSED_DATA_DIR / "market"

    build_market_features(
        RAW_DATA_DIR,
        market_out_dir,
        MARKET_TICKERS
    )

    print("\nAll feature engineering completed! ")