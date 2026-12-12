"""Clean and explore the supplied India air-quality dataset."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "AirQuality.xlsx"
PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "outputs" / "figures"


def main():
    PROCESSED.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)
    df = pd.read_excel(RAW_FILE)

    # Normalize column labels and text fields without changing measured values.
    df.columns = [str(c).strip() for c in df.columns]
    df = df.rename(columns={"city": "City", "place": "Place", "lastupdate": "LastUpdate"})
    for col in ["Country", "State", "City", "Place", "Pollutants"]:
        df[col] = df[col].astype("string").str.strip()
    df["LastUpdate"] = pd.to_datetime(df["LastUpdate"], dayfirst=True, errors="coerce")

    numeric_cols = ["Avg", "Max", "Min"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Keep the full cleaned dataset, including rows with missing measurements.
    df.to_csv(PROCESSED / "air_quality_cleaned.csv", index=False)
    complete = df.dropna(subset=numeric_cols).copy()
    complete.to_csv(PROCESSED / "air_quality_complete_measurements.csv", index=False)

    # Summary tables
    df.isna().sum().rename("missing_values").to_csv(PROCESSED / "missing_values_summary.csv")
    df["Pollutants"].value_counts().rename_axis("Pollutant").reset_index(name="Records").to_csv(
        PROCESSED / "pollutant_record_counts.csv", index=False
    )
    complete.groupby(["State", "Pollutants"], as_index=False)["Avg"].mean().to_csv(
        PROCESSED / "state_pollutant_average.csv", index=False
    )

    # Chart 1: number of observations for each pollutant.
    counts = df["Pollutants"].value_counts().sort_values(ascending=False)
    plt.figure(figsize=(9, 5))
    counts.plot(kind="bar")
    plt.title("Number of Records by Pollutant")
    plt.xlabel("Pollutant")
    plt.ylabel("Number of records")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(FIGURES / "pollutant_record_counts.png", dpi=160)
    plt.close()

    # Chart 2: state-level PM2.5 average, using rows with a reported Avg.
    pm25 = complete[complete["Pollutants"].eq("PM2.5")]
    state_pm25 = pm25.groupby("State")["Avg"].mean().sort_values(ascending=False)
    if not state_pm25.empty:
        plt.figure(figsize=(11, 6))
        state_pm25.plot(kind="bar")
        plt.title("Average PM2.5 Value by State (Available Records)")
        plt.xlabel("State")
        plt.ylabel("Average PM2.5 value (unit not specified in source)")
        plt.xticks(rotation=55, ha="right")
        plt.tight_layout()
        plt.savefig(FIGURES / "statewise_pm25_average.png", dpi=160)
        plt.close()

    # Chart 3: city-level PM10 averages, limited to the ten highest available values.
    pm10 = complete[complete["Pollutants"].eq("PM10")]
    city_pm10 = pm10.groupby("City")["Avg"].mean().nlargest(10).sort_values()
    if not city_pm10.empty:
        plt.figure(figsize=(9, 6))
        city_pm10.plot(kind="barh")
        plt.title("10 Cities with Highest Average PM10 Values")
        plt.xlabel("Average PM10 value (unit not specified in source)")
        plt.ylabel("City")
        plt.tight_layout()
        plt.savefig(FIGURES / "top10_city_pm10.png", dpi=160)
        plt.close()

    print(f"Rows: {len(df)}")
    print(f"Rows with complete Avg/Max/Min: {len(complete)}")
    print(f"States: {df['State'].nunique()}, cities: {df['City'].nunique()}")
    print(f"Pollutants: {', '.join(sorted(df['Pollutants'].dropna().unique()))}")
    print(f"Timestamp values: {df['LastUpdate'].nunique()}")
    print("Saved processed data and figures.")


if __name__ == "__main__":
    main()
