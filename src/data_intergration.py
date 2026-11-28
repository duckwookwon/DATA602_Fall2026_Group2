from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent

raw_dir = ROOT / "data" / "raw"
processed_dir = ROOT / "data" / "processed"

processed_dir.mkdir(parents=True, exist_ok=True)

files = [
    raw_dir / f"wmata_predictions_2026-11-{day}.csv"
    for day in range(21, 28)
]

dfs = []

for file in files:
    df = pd.read_csv(file, dtype=str, keep_default_na=False)
    dfs.append(df)

combined_df = pd.concat(dfs, ignore_index=True)

print("Shape:", combined_df.shape)

combined_df.to_csv(processed_dir / "wmata_7day_combined.csv", index=False)

print("Data integration completed.")
