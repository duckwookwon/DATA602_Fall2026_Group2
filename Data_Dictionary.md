# Data Dictionary

- File: `wmata_7day_merged.csv`
- Source: WMATA Rail Predictions and Station Information APIs
- Collection period: November 21–27, 2026 (UTC)
- Shape: 4,459,850 rows and 21 columns
- Each row represents one train prediction at a station at the time of collection.

## Columns

| Column | Data type | Description | Unit | Valid or observed values | Missing value |
|---|---|---|---|---|---|
| Car | String | Original car count from the API | Cars | `6`, `8`, `-` | Blank |
| Destination | String | Destination display name | N/A | API text | None observed |
| DestinationCode | String | Destination station code | N/A | WMATA destination codes | Blank |
| DestinationName | String | Destination name from the API | N/A | API text | None observed |
| Group | Integer | Track group at the station | N/A | `1`, `2` | None observed |
| Line | String | Rail line code | N/A | `RD`, `BL`, `OR`, `SV`, `YL`, `GR`, `No`, `--` | None observed |
| LocationCode | String | Code of the station where the prediction is reported | N/A | WMATA station codes | None observed |
| LocationName | String | Name of the station where the prediction is reported | N/A | WMATA station names | None observed |
| Min | String | Original arrival prediction or status | Minutes (numeric values) | `1`–`40`, `ARR`, `BRD`, `---` | Blank |
| snapshot_ts | Datetime (UTC) | Time when the API response was collected | N/A | Nov 21–27, 2026 (UTC) | None observed |
| wait_min | Nullable integer | Numeric prediction converted from Min | Minutes | `1`–`40` (observed) | Blank |
| min_status | String | Status derived from Min | N/A | `numeric`, `ARR`, `BRD`, `no_prediction`, `missing`, `other` | None observed |
| car_count | Nullable integer | Numeric car count converted from Car | Cars | `6`, `8` | Blank |
| is_rail_line | Boolean | Whether Line is one of the six regular rail lines | N/A | `True`, `False` | None observed |
| station_code | String | Station code from the station dataset | N/A | WMATA station codes | None observed |
| station_name | String | Name from the station dataset | N/A | WMATA station names | None observed |
| latitude | Float | Station latitude | Degrees | -90 to 90 | None observed |
| longitude | Float | Station longitude | Degrees | -180 to 180 | None observed |
| city | String | City of the station | N/A | Station metadata values | None observed |
| state | String | State or district of the station | N/A | `DC`, `MD`, `VA` | None observed |
| distance_km | Float | Great-circle distance from Metro Center (A01) | km | 0 or greater | None observed |

## Line codes

- RD: Red Line
- BL: Blue Line
- OR: Orange Line
- SV: Silver Line
- YL: Yellow Line
- GR: Green Line
- No, --: Nonstandard line values retained from the API

## Prediction status

| Value | Meaning |
|---|---|
| numeric | Numeric prediction |
| ARR | Arriving |
| BRD | Boarding |
| no_prediction | Original value is `---` |
| missing | Original Min is blank |
| other | Unrecognized status (not observed in this dataset) |

## Missing values

| Column | Missing count | Percentage |
|---|---:|---:|
| DestinationCode | 2,178,630 | 48.850% |
| car_count | 564,540 | 12.658% |
| wait_min | 396,892 | 8.899% |
| Car | 157,777 | 3.538% |
| Min | 18,605 | 0.417% |

Missing values are stored as blank fields in the CSV. Pandas may read nullable integers as floats and timestamps as strings unless data types are specified.

## Notes

- Min and Car retain their original nonblank values. ARR and BRD are not treated as zero minutes.
- LocationCode is matched to station_code. A physical station can have more than one station code.
- distance_km is calculated using the Haversine formula, not rail travel distance.
- wait_min is an API prediction, not an actual arrival or passenger waiting time.