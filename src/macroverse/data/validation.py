import pandas as pd

def validate_dataframe(df, name="Dataset"):

    if df.empty:
        raise ValueError(f"{df} is empty")

    if not isinstance(df.index, pd.DatetimeIndex):
        raise TypeError(
            f"{name} must have DatetimeIndex"
        )

    if df.index.has_duplicates:
        raise ValueError(
            "{name} has duplicate values"
        )

    if not df.index.is_monotonic_increasing:
        raise ValueError(
            f"{name} dates are not sorted"
        )

    if df.isna().all().any():
        raise ValueError(
            f"{name} contains an entirely missing column"
        )

    missing_count = df.isna().sum().sum()

    print(f"\nValidation: {name}")
    print(f"Rows: {len(df)}")
    print(f"Missing values: {missing_count}")
    print("Status: Passed")