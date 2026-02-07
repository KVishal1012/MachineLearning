"""Preprocessing utilities for industrial safety data."""

from __future__ import annotations

import pandas as pd


def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Normalize column names and strip whitespace."""
    cleaned = df.copy()
    cleaned.columns = [col.strip().lower().replace(" ", "_") for col in cleaned.columns]
    return cleaned


def drop_empty_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows that are entirely empty."""
    return df.dropna(how="all").reset_index(drop=True)
