import pandas as pd
import requests
from pathlib import Path

BASE_URL = "https://archive-api.open-meteo.com/v1/archive" 

# Berlin city center
LAT = 52.5200
LON = 13.4050
TZ = "Europe/Berlin"

HOURLY_VARS = [
    # Temperature & moisture
    "temperature_2m",
    "apparent_temperature",
    "dewpoint_2m",
    "relativehumidity_2m",

    # Precipitation & snow detail
    "precipitation",
    "rain",
    "snowfall",
    "snow_depth",

    # Visibility / sky / weather state
    "visibility",
    "weathercode",
    "cloudcover",
    "cloudcover_low",
    "cloudcover_mid",
    "cloudcover_high",

    # Pressure
    "pressure_msl",
    "surface_pressure",

    # Wind
    "windspeed_10m",
    "winddirection_10m",
    "windgusts_10m",

    # Surface/energy (useful for risk, drying, icing proxies)
    "evapotranspiration",
    "et0_fao_evapotranspiration",
    "vapour_pressure_deficit",

    # Daylight + radiation
    "is_day",
    "sunshine_duration",
    "shortwave_radiation",
    "direct_radiation",
    "diffuse_radiation",
]

OUTPUT_DIR = Path("data/raw/weather")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def fetch_year(year: int) -> pd.DataFrame:
    start_date = f"{year}-01-01"
    end_date = f"{year}-12-31"

    params = {
        "latitude": LAT,
        "longitude": LON,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": ",".join(HOURLY_VARS),
        "timezone": TZ,
    }

    r = requests.get(BASE_URL, params=params, timeout=120)
    r.raise_for_status()
    data = r.json()

    hourly = data.get("hourly", {})
    if "time" not in hourly:
        raise ValueError(f"Unexpected API response for {year}: missing hourly.time")

    df = pd.DataFrame(hourly)
    df["time"] = pd.to_datetime(df["time"])
    df.insert(0, "year", year)
    df.insert(1, "lat", LAT)
    df.insert(2, "lon", LON)
    return df

def main():
    for year in [2018, 2019, 2020, 2021]:
        df = fetch_year(year)
        out_path = OUTPUT_DIR / f"weather_{year}.csv"
        df.to_csv(out_path, index=False)
        print(f"[OK] {year}: saved {len(df):,} rows -> {out_path}")

if __name__ == "__main__":
    main()
