# Dataset Metadata

## Schema

- File: `wmata_7day_merged.csv`
- Rows: 4,459,850
- Columns: 21
- Format: CSV
- Time zone: UTC

Dataset schema: [Data_Dictionary.md]

## Validation Rules

| Check | Rule |
|---|---|
| Duplicates | Remove exact duplicate prediction records |
| snapshot_ts | Valid UTC timestamps within the collection period |
| wait_min | Integer or missing |
| car_count | 6, 8, or missing |
| is_rail_line | True only for the six regular rail lines |
| station_code | Unique and non-missing in the station dataset |
| latitude | Between -90 and 90 |
| longitude | Between -180 and 180 |
| distance_km | Nonnegative |
| Merge type | Many-to-one |
| Row count | No records added or removed during merging |
| Station matching | All prediction records matched to station metadata |

## Validation Results

- Removed duplicate records: 1,201
- Invalid timestamps: 0
- Duplicate station codes: 0
- Unmatched prediction records: 0
- Station match rate: 100%
