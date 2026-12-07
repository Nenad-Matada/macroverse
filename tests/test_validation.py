
import pandas as pd
import pytest

from macroverse.data.validation import validate_dataframe

def test_valid_dataframe():

    dates = pd.date_range(
        start="2024-01-01",
        periods=3
    )

    df = pd.DataFrame(
        {"value": [100, 101, 102]},
        index=dates
    )

    assert validate_dataframe(df) is True

def test_empty_dataframe():

    df = pd.DataFrame()

    with pytest.raises(ValueError):
        validate_dataframe(df)

def test_duplicate_dates():

    dates = pd.to_datetime([
        "2024-01-01",
        "2024-01-01"
    ])

    df = pd.DataFrame(
        {"value": [100, 101]},
        index=dates
    )

    with pytest.raises(ValueError):
        validate_dataframe(df)
