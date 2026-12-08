import pandas as pd

from pathlib import Path

def load_series(data_dir, filename):

     file_path = Path(data_dir)/f"{filename}.csv"

     df = pd.read_csv(
          file_path,
          index_col="date",
          parse_dates= True
     )

     df = df.sort_index()

     return df["value"]

def calculate_cpi_features(cpi):

     features = pd.DataFrame(index=cpi.index)

     features["inflation_yoy"] = (
          cpi.pct_change(periods=12, fill_method = None)*100
     )

     return features

def calculate_gdp_features(gdp):

    features = pd.DataFrame(index=gdp.index)

    features["gdp_growth_yoy"] = (
         gdp.pct_change(periods=4, fill_method=None)*100
    )

    features["gdp_growth_qoq_annualized"] = (
         ((gdp/gdp.shift(1))**4 - 1)*100
    )

    return features

def calculate_unemployment_features(unemployment):

     features = pd.DataFrame(index=unemployment.index)

     features["unemplyment_change"] = (
          unemployment.diff()
     )

     features["unemplyment_change_yoy"] = (
          unemployment.diff(periods=12)
     )

     return features

def calculate_rate_features(rate):

     features = pd.DataFrame(index = rate.index)

     features["rate_change"] = rate.diff()

     features["rate_change_3m"] = rate.diff(periods=3)

     return features

def calculate_yield_curve(ten_year, two_year):

     yields = pd.concat(
          [
               ten_year.rename("10Y"),
               two_year.rename("2Y")
          ],
          axis=1,
          join="inner"
     )

     yields["yield_spread"] = yields["10Y"] - yields["2Y"]

     return yields

