
import numpy as np
import pandas as pd

from macroverse.features.macro_features import (
    calculate_cpi_features,
    calculate_gdp_features,
    calculate_yield_curve
)

from macroverse.features.market_features import (
    calculate_market_features
)


def test_cpi_inflation():

    dates = pd.date_range(
        "2023-01-01",
        periods=13,
        freq="MS"
    )

    cpi = pd.Series(
        [100] * 12 + [105],
        index=dates
    )

    result = calculate_cpi_features(cpi)

    assert np.isclose(
        result["inflation_yoy"].iloc[-1],
        5.0
    )


def test_gdp_growth():

    dates = pd.date_range(
        "2023-01-01",
        periods=5,
        freq="QS"
    )

    gdp = pd.Series(
        [100, 102, 104, 106, 110],
        index=dates
    )

    result = calculate_gdp_features(gdp)

    expected = (110 / 100 - 1) * 100

    assert np.isclose(
        result["gdp_growth_yoy"].iloc[-1],
        expected
    )


def test_yield_curve():

    dates = pd.date_range(
        "2024-01-01",
        periods=2
    )

    ten_year = pd.Series([4.5, 4.0], index=dates)

    two_year = pd.Series([4.0, 4.2], index=dates)

    result = calculate_yield_curve(
        ten_year,
        two_year
    )

    assert np.isclose(
        result["yield_spread"].iloc[0],
        0.5
    )

    assert np.isclose(
        result["yield_spread"].iloc[1],
        -0.2
    )


def test_market_returns():

    dates = pd.date_range(
        "2024-01-01",
        periods=30,
        freq="B"
    )

    prices = pd.DataFrame(
        {"price": np.linspace(100, 130, 30)},
        index=dates
    )

    result = calculate_market_features(prices)

    assert "simple_return" in result.columns

    assert "log_return" in result.columns

    assert "annualized_volatility" in result.columns

    assert pd.isna(result["simple_return"].iloc[0])
