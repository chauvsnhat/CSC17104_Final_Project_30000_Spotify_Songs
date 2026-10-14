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
