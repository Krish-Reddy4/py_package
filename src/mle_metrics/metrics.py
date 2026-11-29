"""Regression metric implementations using the Python standard library."""

from collections.abc import Sequence
from math import sqrt


def _validate_inputs(y_true: Sequence[float], y_pred: Sequence[float]) -> None:
    """Check that metric inputs are non-empty sequences of equal length."""
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have the same length")
    if len(y_true) == 0:
        raise ValueError("y_true and y_pred must not be empty")


def mape(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    """Return mean absolute percentage error as a percentage.

    Observations with zero actual values are skipped. Raises ``ValueError`` if
    all actual values are zero.
    """
    _validate_inputs(y_true, y_pred)
    pairs = [(actual, predicted) for actual, predicted in zip(y_true, y_pred) if actual != 0]
    if not pairs:
        raise ValueError("MAPE is undefined when all y_true values are zero")
    return sum(abs((actual - predicted) / actual) for actual, predicted in pairs) / len(pairs) * 100


def wmape(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    """Return weighted absolute percentage error as a percentage.

    Defined as ``sum(abs(y_true - y_pred)) / sum(abs(y_true)) * 100``.
    Raises ``ValueError`` if the denominator is zero.
    """
    _validate_inputs(y_true, y_pred)
    denominator = sum(abs(actual) for actual in y_true)
    if denominator == 0:
        raise ValueError("WMAPE is undefined when all y_true values are zero")
    return sum(abs(actual - predicted) for actual, predicted in zip(y_true, y_pred)) / denominator * 100


def rmse(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    """Return root mean squared error in the same units as the input values."""
    _validate_inputs(y_true, y_pred)
    mean_squared_error = sum(
        (actual - predicted) ** 2 for actual, predicted in zip(y_true, y_pred)
    ) / len(y_true)
    return sqrt(mean_squared_error)


def r2_score(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    """Return the coefficient of determination (R-squared).

    Raises ``ValueError`` for fewer than two observations or if all actual
    values are identical, where the score is undefined.
    """
    _validate_inputs(y_true, y_pred)
    if len(y_true) < 2:
        raise ValueError("R-squared requires at least two observations")

    mean_actual = sum(y_true) / len(y_true)
    total_sum_squares = sum((actual - mean_actual) ** 2 for actual in y_true)
    if total_sum_squares == 0:
        raise ValueError("R-squared is undefined when all y_true values are identical")

    residual_sum_squares = sum(
        (actual - predicted) ** 2 for actual, predicted in zip(y_true, y_pred)
    )
    return 1 - residual_sum_squares / total_sum_squares
