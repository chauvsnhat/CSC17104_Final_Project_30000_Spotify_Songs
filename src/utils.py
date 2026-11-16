"""
Helper utilities for data cleaning, vectorized feature engineering,
statistical testing, and visual styling.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def set_aesthetic_style():
    """Apply unified aesthetic styling for all Matplotlib/Seaborn plots in project."""
    import seaborn as sns

    sns.set_theme(style="whitegrid", font="DejaVu Sans")
    plt.rcParams["figure.figsize"] = (10, 6)
    plt.rcParams["figure.dpi"] = 120
    plt.rcParams["axes.titlesize"] = 14
    plt.rcParams["axes.titleweight"] = "bold"
    plt.rcParams["axes.labelsize"] = 12
    plt.rcParams["xtick.labelsize"] = 10
    plt.rcParams["ytick.labelsize"] = 10
    plt.rcParams["legend.fontsize"] = 10


def parse_release_year(date_series: pd.Series) -> pd.Series:
    """
    Safely extract 4-digit release year from mixed date strings
    (YYYY, YYYY-MM, YYYY-MM-DD). Raises ValueError if invalid years exist.
    """
    years = pd.to_numeric(date_series.astype(str).str.slice(0, 4), errors="raise")
    return years.astype(int)


def print_row_count_change(
    df_before: pd.DataFrame,
    df_after: pd.DataFrame,
    step_name: str,
):
    """
    Print and verify row count changes before and after a preprocessing step.
    """
    count_before = len(df_before)
    count_after = len(df_after)
    diff = count_after - count_before
    pct = (diff / count_before) * 100 if count_before > 0 else 0.0
    print(
        f"[{step_name}] Row count change: "
        f"{count_before:,} -> {count_after:,} ({diff:+,} rows, {pct:+.2f}%)"
    )


def count_iqr_outliers(series: pd.Series, k: float = 1.5) -> dict:
    """
    Compute IQR fences and outlier counts for a numeric Series (excluding NaN).
    """
    clean = series.dropna().to_numpy(dtype=float)
    if len(clean) == 0:
        raise ValueError("Cannot compute IQR outliers on an empty series.")
    q1, q3 = np.percentile(clean, [25, 75])
    iqr = float(q3 - q1)
    lower = float(q1 - k * iqr)
    upper = float(q3 + k * iqr)
    n_low = int(np.sum(clean < lower))
    n_high = int(np.sum(clean > upper))
    n_total = n_low + n_high
    return {
        "q1": float(q1),
        "q3": float(q3),
        "iqr": iqr,
        "lower_fence": lower,
        "upper_fence": upper,
        "n_low": n_low,
        "n_high": n_high,
        "n_outliers": n_total,
        "pct_outliers": float(n_total / len(clean) * 100.0),
    }


def classify_russell_mood(energy: pd.Series, valence: pd.Series) -> np.ndarray:
    """
    Vectorized classification into Russell's Circumplex Emotion Quadrants
    using threshold 0.5 on energy and valence (no Python row loops).
    """
    hi_e = np.asarray(energy) > 0.5
    hi_v = np.asarray(valence) > 0.5
    conditions = [
        hi_e & hi_v,
        hi_e & (~hi_v),
        (~hi_e) & (~hi_v),
        (~hi_e) & hi_v,
    ]
    choices = [
        "Q1: Exuberant (Vui sướng)",
        "Q2: Intense (Dữ dội)",
        "Q3: Depressing (Trầm buồn)",
        "Q4: Chill (Thư thái)",
    ]
    return np.select(conditions, choices, default="Unknown")


def standardize_matrix(df: pd.DataFrame, feature_cols: list[str]) -> np.ndarray:
    """
    Return z-score standardized 2D NumPy matrix for the selected numeric columns.
    """
    X = df[feature_cols].to_numpy(dtype=float)
    mean = X.mean(axis=0)
    std = X.std(axis=0)
    if np.any(std == 0):
        raise ValueError("Cannot standardize column with zero standard deviation.")
    return (X - mean) / std


def compute_centroid_metrics(
    X_z: np.ndarray,
    centroid: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Compute vectorized Euclidean distance and cosine similarity from each row
    of standardized matrix X_z (N x d) to a target centroid vector (d,).
    """
    diff = X_z - centroid[None, :]
    euclidean_dist = np.sqrt((diff ** 2).sum(axis=1))

    x_norms = np.linalg.norm(X_z, axis=1)
    c_norm = float(np.linalg.norm(centroid))
    denom = x_norms * c_norm
    with np.errstate(divide="ignore", invalid="ignore"):
        cosine_sim = np.where(denom > 0, (X_z @ centroid) / denom, np.nan)
    return euclidean_dist, cosine_sim


def calculate_cohen_d(x: pd.Series, y: pd.Series) -> float:
    """
    Calculate Cohen's d effect size for two independent samples: (mean(x) - mean(y)) / s_pooled.
    """
    x_arr = np.asarray(x, dtype=float)
    y_arr = np.asarray(y, dtype=float)
    nx, ny = len(x_arr), len(y_arr)
    if nx < 2 or ny < 2:
        raise ValueError("Both samples must have at least 2 observations.")
    var_x = float(np.var(x_arr, ddof=1))
    var_y = float(np.var(y_arr, ddof=1))
    pooled_std = float(np.sqrt(((nx - 1) * var_x + (ny - 1) * var_y) / (nx + ny - 2)))
    return float((np.mean(x_arr) - np.mean(y_arr)) / pooled_std) if pooled_std > 0 else 0.0


def bootstrap_mean_diff_ci(
    x: pd.Series,
    y: pd.Series,
    n_boot: int = 1000,
    ci: float = 95.0,
    random_state: int = 42,
    chunk_size: int = 200,
) -> tuple[float, float]:
    """
    Compute non-parametric bootstrap confidence interval for mean(x) - mean(y)
    using chunked vectorized NumPy resampling to balance speed and memory.
    """
    rng = np.random.default_rng(random_state)
    x_arr = np.asarray(x, dtype=float)
    y_arr = np.asarray(y, dtype=float)
    nx, ny = len(x_arr), len(y_arr)
    if nx == 0 or ny == 0:
        raise ValueError("Input samples for bootstrap CI must be non-empty.")

    boot_diffs = np.empty(n_boot, dtype=float)
    for start in range(0, n_boot, chunk_size):
        bs = min(chunk_size, n_boot - start)
        idx_x = rng.integers(0, nx, size=(bs, nx))
        idx_y = rng.integers(0, ny, size=(bs, ny))
        boot_diffs[start : start + bs] = (
            x_arr[idx_x].mean(axis=1) - y_arr[idx_y].mean(axis=1)
        )

    alpha = (100.0 - ci) / 2.0
    lower = float(np.percentile(boot_diffs, alpha))
    upper = float(np.percentile(boot_diffs, 100.0 - alpha))
    return lower, upper


def track_level_hit_rate(
    track_ids: pd.Series,
    y_true: pd.Series,
    y_pred: pd.Series,
) -> float:
    """
    Fraction of unique tracks for which the prediction matches AT LEAST ONE of
    the track's true labels. Used for multi-genre tracks: identical audio
    features appear with several genre labels, so a single prediction can at
    most be correct for one row; this metric counts the track as a hit if the
    predicted genre is any of its genres.
    """
    hits = pd.DataFrame({
        "track_id": np.asarray(track_ids),
        "hit": np.asarray(y_true) == np.asarray(y_pred),
    })
    if hits.empty:
        raise ValueError("Cannot compute hit rate on empty inputs.")
    return float(hits.groupby("track_id")["hit"].any().mean())


def subgroup_accuracy_table(
    df: pd.DataFrame,
    group_col: str,
    y_true_col: str = "y_true",
    y_pred_col: str = "y_pred",
    min_n: int = 1,
) -> pd.DataFrame:
    """
    Per-subgroup sample size and accuracy (vectorized groupby), sorted from the
    worst to the best subgroup. Subgroups smaller than min_n are dropped.
    """
    correct = (df[y_true_col].to_numpy() == df[y_pred_col].to_numpy())
    table = (
        pd.DataFrame({group_col: df[group_col].to_numpy(), "correct": correct})
        .groupby(group_col, observed=True)["correct"]
        .agg(n="size", accuracy="mean")
    )
    table = table[table["n"] >= min_n]
    return table.sort_values("accuracy").reset_index()
