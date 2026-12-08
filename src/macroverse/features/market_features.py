import numpy as np
import pandas as pd

from pathlib import Path

def calculate_market_features(price_data, rolling_window=21):

    features = pd.DataFrame(index=price_data.index)

    prices = price_data["price"]

    # simple returns
    features["simple_return"] = (
        prices.pct_change(fill_method=None)
    )

    # log daily return
    features["log_return"] = np.log(
        prices/prices.shift(1)
    )

    # rolling daily volatility
    features["rolling_volatility"] = (
        features["log_return"].rolling(window=rolling_window).std()
    )

    # annualized volatility
    features["annualized_volatility"] = (
        features["rolling_volatility"]*np.sqrt(252)
    )

    return features

def load_market_prices(data_dir, ticker_name):

    file_path = Path(data_dir) / f"{ticker_name}.csv"

    df = pd.read_csv(file_path,
                     index_col="Date",
                     parse_dates=True)

    df = df.sort_index()

    return df

def build_market_features(data_dir, output_dir, tickers):

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    all_returns = []

    for name in tickers:

        prices = load_market_prices(data_dir, name)

        features = calculate_market_features(prices)

        features.to_csv(
            output_dir / f"{name}_features.csv"
        )

        # collecting returns for cross-asset analysis
        returns = features["simple_return"].rename(name)

        all_returns.append(returns)

    # combining returns using actual observation dates
    combined_returns = pd.concat(
        all_returns,
        axis=1,
        join="outer"
    )

    combined_returns.to_csv(
        output_dir / "cross_asset_returns.csv"
    )

    return combined_returns