"""
fetch_data.py - Week 8: get data from an API and save it as DATA/raw.csv.

Run it:  python fetch_data.py
"""

from pathlib import Path

import pandas as pd
import requests

# ---- Settings: the only part you change for your own data ----------------

URL = "https://disease.sh/v3/covid-19/countries"
RENAME = {"countryInfo_iso3": "iso3"}
KEEP = ["country", "iso3", "continent", "population", "cases", "deaths", "recovered", "tests"]
MUST_HAVE = ["cases", "continent"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"


# ---- The class ----------------------------------------------------------------

class CovidData:
    """Gets the COVID data from the API, cleans it and saves it as a CSV file."""

    def __init__(self, url, path):
        self.url = url          # where the data comes from
        self.path = path        # where the CSV will be saved
        self.df = None          # the table - empty until fetch() works

    def fetch(self):
        """Ask the API for the data and turn it into a table. Returns True if it worked."""
        try:
            response = requests.get(self.url, timeout=15)
            response.raise_for_status()
            self.df = pd.json_normalize(response.json(), sep="_")
            return True
        except requests.RequestException as error:
            print("Could not get the data:", error)
            return False

    def clean(self):
        """Rename, keep only the columns we need, and drop rows with missing values."""
        self.df = self.df.rename(columns=RENAME)
        self.df = self.df[KEEP]
        self.df = self.df.dropna(subset=MUST_HAVE)

    def save(self):
        """Save the table as a CSV file."""
        self.path.parent.mkdir(exist_ok=True)
        self.df.to_csv(self.path, index=False)
        print(f"Saved {len(self.df)} rows to {self.path}")


if __name__ == "__main__":
    covid = CovidData(URL, RAW_FILE)
    if covid.fetch():
        covid.clean()
        covid.save()
