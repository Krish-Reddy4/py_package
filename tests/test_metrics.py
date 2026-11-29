import pytest

from mle_metrics import mape, r2_score, rmse, wmape


def test_mape_returns_mean_absolute_percentage_as_percent():
    assert mape([100, 200], [110, 180]) == pytest.approx(10)


def test_mape_skips_zero_actual_values():
    assert mape([100, 0, 200], [110, 50, 180]) == pytest.approx(10)


def test_mape_rejects_all_zero_actual_values():
    with pytest.raises(ValueError, match="all y_true values are zero"):
        mape([0, 0], [1, 2])


def test_wmape_returns_weighted_percentage():
    assert wmape([100, 200], [110, 180]) == pytest.approx(10)


def test_wmape_rejects_zero_denominator():
    with pytest.raises(ValueError, match="all y_true values are zero"):
        wmape([0, 0], [1, 2])


def test_rmse_returns_root_mean_squared_error():
    assert rmse([3, -0.5, 2, 7], [2.5, 0, 2, 8]) == pytest.approx(0.6123724357)


def test_r2_score_returns_coefficient_of_determination():
    assert r2_score([3, -0.5, 2, 7], [2.5, 0, 2, 8]) == pytest.approx(0.9486081370)


@pytest.mark.parametrize("metric", [mape, wmape, rmse, r2_score])
def test_metrics_reject_empty_inputs(metric):
    with pytest.raises(ValueError, match="must not be empty"):
        metric([], [])


@pytest.mark.parametrize("metric", [mape, wmape, rmse, r2_score])
def test_metrics_reject_different_input_lengths(metric):
    with pytest.raises(ValueError, match="same length"):
        metric([1], [1, 2])


def test_r2_score_requires_at_least_two_observations():
    with pytest.raises(ValueError, match="at least two"):
        r2_score([1], [1])


def test_r2_score_rejects_constant_actual_values():
    with pytest.raises(ValueError, match="all y_true values are identical"):
        r2_score([2, 2], [2, 2])
