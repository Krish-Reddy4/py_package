# py-package

A small Python package with common regression metrics, implemented using only the Python standard library.

## Metrics

- `mape`: mean absolute percentage error, returned as a percentage. Zero actual values are skipped; raises `ValueError` if all actual values are zero.
- `wmape`: weighted absolute percentage error, returned as a percentage: `sum(abs(y_true - y_pred)) / sum(abs(y_true)) * 100`. Raises `ValueError` if the denominator is zero.
- `rmse`: root mean squared error, in the same units as the input values.
- `r2_score`: coefficient of determination. Raises `ValueError` if there are fewer than two observations or all actual values are identical.

Every function expects non-empty, equal-length sequences of numbers.

## Example

```python
from py_package import mape, r2_score, rmse, wmape

y_true = [100, 200, 300]
y_pred = [110, 180, 330]

print(mape(y_true, y_pred))
print(wmape(y_true, y_pred))
print(rmse(y_true, y_pred))
print(r2_score(y_true, y_pred))
```

## Run locally

From the project directory, run the example using the project's `.venv`:

```console
uv run python -c "from py_package import rmse; print(rmse([1, 2, 3], [1, 2, 4]))"
```

To run automated tests, install pytest as a development dependency and run it:

```console
uv add --dev pytest
uv run pytest
```
