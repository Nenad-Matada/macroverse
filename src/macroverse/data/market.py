import yfinance as yf
import pandas as pd

class MarketDataClient:

    def get_prices(self, ticker, start_date = "2000-01-01"):

        asset = yf.Ticker(ticker)

        df = asset.history(
            start = start_date,
            auto_adjust = True
        )

        if df.empty:
            raise ValueError(f"No market data found for {ticker}")

        df = df[["Close"]]

        df = df.rename(
            columns= {"Close": "price"}
        )

        df.index = pd.to_datetime(df.index)

        if df.index.tz is not None:
            df.index = df.index.tz_localize(None)

        # df.index.name = "data"

        df = df.sort_index()

        return df