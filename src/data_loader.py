"""
Data loading and downloading utilities for Spotify Songs dataset.
"""

from pathlib import Path
import urllib.request
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SPOTIFY_URL = (
    "https://raw.githubusercontent.com/rfordatascience/"
    "tidytuesday/master/data/2020/2020-01-21/spotify_songs.csv"
)


def get_data_path(rel_path: str = "data/raw/spotify_songs.csv") -> Path:
    """Resolve path relative to the repository root unless already absolute."""
    p = Path(rel_path)
    if p.is_absolute():
        return p
    return PROJECT_ROOT / p


def load_spotify_data(
    file_path: str = "data/raw/spotify_songs.csv",
    auto_download: bool = True,
) -> pd.DataFrame:
    """
    Load Spotify dataset from local CSV file.
    If the file is not found and auto_download is True, download it from TidyTuesday.
    """
    resolved_path = get_data_path(file_path)
    if not resolved_path.exists():
        if auto_download:
            print(
                f"[DataLoader] File not found at '{resolved_path}'. "
                "Downloading from TidyTuesday source..."
            )
            resolved_path.parent.mkdir(parents=True, exist_ok=True)
            urllib.request.urlretrieve(SPOTIFY_URL, resolved_path)
            print(f"[DataLoader] Successfully downloaded and saved to '{resolved_path}'.")
        else:
            raise FileNotFoundError(
                f"Dataset not found at {resolved_path} and auto_download=False."
            )

    print(f"[DataLoader] Loading dataset from '{resolved_path}'...")
    df = pd.read_csv(resolved_path)
    if df.empty:
        raise ValueError(f"Loaded dataset from '{resolved_path}' is empty.")
    print(f"[DataLoader] Loaded {df.shape[0]:,} rows and {df.shape[1]} columns.")
    return df
