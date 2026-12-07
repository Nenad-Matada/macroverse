import os
import requests
import pandas as pd

from dotenv import load_dotenv 

load_dotenv()

BASE_URL = "https://api.stlouisfed.org/fred/series/observations"

class FREDClient:

    def __init__(self):
        self.api_key = os.getenv("FRED_API_KEY")

        if not self.api_key:
            raise ValueError("FRED API not found in .env")


    def get_series(self, series_id, start_date="2000-01-01"):

        params = {
            "series_id" : series_id,
            "api_key" : self.api_key,
            "file_type" : "json",
            "observation_start": start_date
        }

        response = requests.get(
            BASE_URL,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        observations = data["observations"]

        if not observations:
            raise ValueError(f"No observations found for {series_id}")

        df = pd.DataFrame(observations)

        df = df[["date", "value"]]

        df["date"] = pd.to_datetime(df["date"])

        df["value"] = pd.to_numeric(
            df["value"],
            errors= "coerce"
        )

        df = df.set_index("date")

        df = df.sort_index()

        df.index.name = "date"

        return df