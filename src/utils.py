"""
Helper utilities for data cleaning, date parsing, and visual styling.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def set_aesthetic_style():
    """Apply unified aesthetic styling for all Matplotlib/Seaborn plots in project."""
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
    Safely extract 4-digit release year from date strings with mixed formats (YYYY, YYYY-MM, YYYY-MM-DD).
    """
    return date_series.astype(str).str.slice(0, 4).astype(int)

def print_row_count_change(df_before: pd.DataFrame, df_after: pd.DataFrame, step_name: str):
    """
    Utility to print and document row count changes before and after a preprocessing step.
    Satisfies project requirement: after every step changing data, check and report row count.
    """
    count_before = len(df_before)
    count_after = len(df_after)
    diff = count_after - count_before
    pct = (diff / count_before) * 100 if count_before > 0 else 0
    print(f"[{step_name}] Row count change: {count_before:,} -> {count_after:,} ({diff:+,} rows, {pct:+.2f}%)")

def calculate_cohen_d(x: pd.Series, y: pd.Series) -> float:
    """
    Calculate Cohen's d effect size for two independent samples.
    Measures the standardized difference between two means.
    """
    import numpy as np
    nx, ny = len(x), len(y)
    var_x, var_y = x.var(ddof=1), y.var(ddof=1)
    pooled_std = np.sqrt(((nx - 1) * var_x + (ny - 1) * var_y) / (nx + ny - 2))
    return float((x.mean() - y.mean()) / pooled_std) if pooled_std > 0 else 0.0

def bootstrap_mean_diff_ci(x: pd.Series, y: pd.Series, n_boot: int = 1000, ci: float = 95.0, random_state: int = 42):
    """
    Compute non-parametric bootstrap confidence interval for the difference of two means (mean(x) - mean(y)).
    """
    import numpy as np
    rng = np.random.default_rng(random_state)
    x_arr = np.asarray(x)
    y_arr = np.asarray(y)
    
    boot_diffs = np.empty(n_boot)
    for i in range(n_boot):
        sample_x = rng.choice(x_arr, size=len(x_arr), replace=True)
        sample_y = rng.choice(y_arr, size=len(y_arr), replace=True)
        boot_diffs[i] = sample_x.mean() - sample_y.mean()
    
    alpha = (100.0 - ci) / 2.0
    lower = float(np.percentile(boot_diffs, alpha))
    upper = float(np.percentile(boot_diffs, 100.0 - alpha))
    return lower, upper

