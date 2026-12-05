# Data

## Data Access

The raw and processed datasets are hosted in a private
Hugging Face dataset repository.

https://huggingface.co/datasets/DATA602-Fall2026-Group2/WMATA_Dataset

Access is restricted to authorized organization members.

## Download Instructions

From the project root directory, run:

    pip install -r requirements.txt
    hf auth login
    python src/download_data.py

The script downloads the CSV files into the raw/ and
processed/ directories.

## Raw Data

- WMATA rail predictions (November 20–28, 2026)
- WMATA station information (wmata_stations.csv)

Only seven complete UTC days (November 21–27, 2026)
were used in the final analysis.

## Processed Data

| File | Records |
| --- | ---: |
| wmata_7day_combined.csv | 4,461,051 |
| wmata_7day_cleaned.csv | 4,459,850 |
| wmata_stations_cleaned.csv | 102 |
| wmata_7day_merged.csv | 4,459,850 |

## Metadata

- [Metadata](metadata/metadata.md)
- [Data Dictionary](../Data_Dictionary.md)
- [Datasheet](../Datasheet.md)