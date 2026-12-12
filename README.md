# India Air Pollution Analysis

Exploratory data analysis (EDA) of air-quality observations across Indian states and cities using Python.

This repository contains the original Excel dataset, a Python analysis script, processed CSV summaries, and visualizations.

## Project overview

The analysis explores the distribution of recorded pollutant observations and compares available average values across states and cities.

### Dataset snapshot

The supplied workbook contains:

- **824 records** and **9 columns**
- **17 states** and **71 cities**
- Seven pollutant labels: `PM2.5`, `PM10`, `NO2`, `NH3`, `SO2`, `CO`, and `OZONE`
- One recorded timestamp: `21-12-2018 03:00:00`
- 36 missing values in each of `Avg`, `Max`, and `Min`

> **Important:** The supplied data represents a single timestamp, not a time series. The workbook does not specify measurement units. Therefore, the charts show source values without assigning units, and this project does not claim to show pollution trends over time.

## Tools and libraries

- Python
- pandas
- Matplotlib
- openpyxl

## Repository contents

```text
india-air-pollution-analysis/
├── AirQuality.xlsx
├── analyze_air_quality.py
├── requirements.txt
├── air_quality_cleaned.csv
├── air_quality_complete_measurements.csv
├── missing_values_summary.csv
├── pollutant_record_counts.csv
├── state_pollutant_average.csv
├── pollutant_record_counts.png
├── statewise_pm25_average.png
└── top10_city_pm10.png
```

The CSV files are processed outputs generated from the Excel workbook. The PNG files are the visualizations produced by the analysis script.

## Visualizations

### Number of records by pollutant

![Number of records by pollutant](pollutant_record_counts.png)

### Average PM2.5 value by state

![Average PM2.5 value by state](statewise_pm25_average.png)

### Ten cities with the highest available average PM10 values

![Top 10 cities by average PM10](top10_city_pm10.png)

## How to run the project

1. Install Python 3.10 or later.
2. Clone or download this repository.
3. Open a terminal in the repository folder.
4. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the analysis:

   ```bash
   python analyze_air_quality.py
   ```

The script reads `AirQuality.xlsx`, creates processed CSV files, and saves the charts in `outputs/figures/`.

## Analysis workflow

1. Load the Excel workbook using pandas.
2. Clean column names and text fields.
3. Convert the measurement columns (`Avg`, `Max`, and `Min`) to numeric values.
4. Summarize missing values and pollutant record counts.
5. Calculate average values by state and pollutant.
6. Create state-level PM2.5 and city-level PM10 visualizations.

## Data limitations

- The source workbook does not document measurement units.
- All records share the same recorded timestamp, so temporal trends cannot be inferred.
- Missing measurement values are retained in the cleaned dataset. A separate complete-measurements dataset is used for calculations that require `Avg`, `Max`, and `Min`.
- Raw values for different pollutants should not be directly compared or ranked against one another without confirming their units and measurement scales.
- The source dataset's original publisher/provenance has not yet been confirmed.

## Project contribution

This repository documents the analysis workflow, data preparation, summary tables, and visualizations. Add a short, accurate description of your own work and your teammates' contributions before presenting this as a team project in a portfolio.

## Future improvements

- Add a Jupyter notebook with step-by-step explanations.
- Confirm and cite the original dataset source.
- Add a data dictionary and explain the findings from each chart.
- Improve the analysis with additional validated data collected across multiple dates.

