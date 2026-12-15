"""Download selected World Bank indicators for East African countries."""

import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

COUNTRIES = "RWA;KEN;UGA;TZA;BDI"
INDICATORS = {
    "NE.TRD.GNFS.ZS": "trade_pct_gdp",
    "IT.NET.USER.ZS": "internet_users_pct",
    "LP.LPI.OVRL.XQ": "lpi_overall",
}

output = Path(__file__).resolve().parent.parent / "data" / "worldbank_indicators.csv"


def fetch_indicator(code):
    params = urlencode({"format": "json", "date": "2015:2023", "per_page": 1000})
    url = f"https://api.worldbank.org/v2/country/{COUNTRIES}/indicator/{code}?{params}"

    with urlopen(url, timeout=30) as response:
        data = json.load(response)

    if not isinstance(data, list) or len(data) < 2 or not isinstance(data[1], list):
        raise ValueError(f"Unexpected API response for {code}: {data}")

    return data[1]


def main():
    rows = {}

    for code, column in INDICATORS.items():
        print(f"Fetching {column}...")
        for item in fetch_indicator(code):
            key = (item["countryiso3code"], item["date"])
            row = rows.setdefault(
                key,
                {"iso3": key[0], "country": item["country"]["value"], "year": key[1]},
            )
            row[column] = item["value"]

    output.parent.mkdir(parents=True, exist_ok=True)
    columns = ["iso3", "country", "year"] + list(INDICATORS.values())

    with output.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows[key] for key in sorted(rows))

    print(f"Saved {len(rows)} rows to {output}")


if __name__ == "__main__":
    main()
