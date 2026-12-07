from config.settings import (
    FRED_SERIES,
    MARKET_TICKERS,
    START_DATE,
    RAW_DATA_DIR
)

from macroverse.data.fred import FREDClient
from macroverse.data.market import MarketDataClient
from macroverse.data.validation import validate_dataframe

class DataPipeline:

    def __init__(self):

        self.fred = FREDClient()
        self.market = MarketDataClient()

        RAW_DATA_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

    def collect_fred_data(self):

        print(f"Downloading FRED Economic data....")

        for name, series_id in FRED_SERIES.items():

            df = self.fred.get_series(series_id, START_DATE)

            validate_dataframe(df, name)

            file_path = RAW_DATA_DIR / f"{name}.csv"

            df.to_csv(file_path)

            print(f"Saved : {file_path}")


    def collect_market_data(self):

        print(f"Downloading Market data....")

        for name, ticker in MARKET_TICKERS.items():

            df = self.market.get_prices(ticker, START_DATE)

            validate_dataframe(df, name)

            file_path = RAW_DATA_DIR / f"{name}.csv"

            df.to_csv(file_path)

            print(f"Saved : {file_path}")


    def run(self):

        print("=" * 50)
        print("Macroverse Data Pipeline")
        print("=" * 50)

        self.collect_fred_data()
        self.collect_market_data()

        print("\nData collection completed successfully !!")