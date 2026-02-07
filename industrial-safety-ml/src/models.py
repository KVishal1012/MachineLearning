"""Model training and evaluation helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np


@dataclass
class ModelResult:
    model: Any
    metrics: dict[str, float]


def mean_absolute_error(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute MAE without external dependencies."""
    return float(np.mean(np.abs(y_true - y_pred)))
