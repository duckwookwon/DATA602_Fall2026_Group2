from pathlib import Path
from huggingface_hub import snapshot_download

data_dir = Path(__file__).resolve().parents[1] / "data"

snapshot_download(
    repo_id="DATA602-Fall2026-Group2/WMATA_Dataset",
    repo_type="dataset",
    local_dir=data_dir,
    allow_patterns=["raw/*.csv", "processed/*.csv"],
    token=True
)

print("Download complete.")