import re
import argparse
from pathlib import Path
from common import read_csv, write_csv
parser = argparse.ArgumentParser()
parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parent.parent)
root = parser.parse_args().root.resolve()
income_path = root / "data/raw/ACSST5Y2023.S1901-Data.csv"
education_path = root / "data/raw/ACSST5Y2023.S1501-Data.csv"
_, income_rows = read_csv(income_path)
_, education_rows = read_csv(education_path)
def extract_counties(rows, variable):
    counties = {}
    for row in rows:
        geo_id = row["GEO_ID"]
        if not re.fullmatch(r"0500000US[0-9]{5}", geo_id):
            continue
        fips = geo_id[-5:]
        if fips in counties:
            raise ValueError(f"Duplicate county: {fips}")
        counties[fips] = row[variable]
    return counties
income = extract_counties(income_rows, "S1901_C01_012E")
education = extract_counties(education_rows, "S1501_C02_015E")
counties = sorted(set(income) | set(education))
rows = []
for fips in counties:
    rows.append({
        "fips": fips,
        "period_start": 2019,
        "period_end": 2023,
        "median_household_income": income.get(fips, ""),
        "bachelors_pct": education.get(fips, "")
    })
fields = [
    "fips",
    "period_start",
    "period_end",
    "median_household_income",
    "bachelors_pct"
]
output = root / "data/staged/acs.csv"
write_csv(output, fields, rows)
print("Income counties:", len(income))
print("Education counties:", len(education))
print("Matched counties:", len(set(income) & set(education)))
print("Total staged counties:", len(rows))
print("ACS dataset saved to:", output)
