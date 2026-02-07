"""Feature engineering helpers."""

from __future__ import annotations

import pandas as pd


def add_ratio_feature(df: pd.DataFrame, numerator: str, denominator: str, name: str) -> pd.DataFrame:
    """Add a safe ratio feature, avoiding division by zero."""
    result = df.copy()
    denom = result[denominator].replace(0, pd.NA)
    result[name] = result[numerator] / denom
    return result
