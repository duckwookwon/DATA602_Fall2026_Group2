# Dataset Datasheet

## Motivation

- Study how WMATA predicted arrival times vary by rail line, time of day, and distance from Metro Center.
- Provide a dataset for exploratory analysis of Metrorail prediction patterns.

## Collection Methodology

- Source: WMATA Rail Predictions and Station Information APIs.
- Collection period: November 21–27, 2026 (UTC).
- Prediction data was collected every minute using a Python script scheduled with cron on a DigitalOcean server.
- Exact duplicate records were removed, and blank fields were treated as missing values.
- Station metadata was joined to the prediction data using station codes. Distance from Metro Center was calculated using the Haversine formula.
- Final dataset: `wmata_7day_merged.csv` (4,459,850 rows, 21 columns).

## Known Limitations

- The data contains predicted arrival times, not actual arrival times or passenger waiting times.
- There is no unique train ID to track individual trains over time.
- Prediction records are available for 9,718 of the 10,080 minutes in the collection period (96.41%).
- Some fields are missing, especially destination codes (48.85%).
- The collection period covers only seven days and includes Thanksgiving.