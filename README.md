# mle-metrics

A small Python package with common regression metrics, implemented using only the Python standard library.

- Distribution name: `mle-metrics`
- Python import name: `mle_metrics`
- Requires Python 3.11 or newer

## Metrics

- `mape`: mean absolute percentage error, returned as a percentage. Zero actual values are skipped; raises `ValueError` if all actual values are zero.
- `wmape`: weighted absolute percentage error, returned as a percentage: `sum(abs(y_true - y_pred)) / sum(abs(y_true)) * 100`. Raises `ValueError` if the denominator is zero.
- `rmse`: root mean squared error, in the same units as the input values.
- `r2_score`: coefficient of determination. Raises `ValueError` if there are fewer than two observations or all actual values are identical.

Every function expects non-empty, equal-length sequences of numbers.

## Use the package

Install from PyPI:

```powershell
uv add mle-metrics
```

Or install with pip:

```powershell
python -m pip install mle-metrics
```

Import and call the metrics:

```python
from mle_metrics import mape, r2_score, rmse, wmape

y_true = [100, 200, 300]
y_pred = [110, 180, 330]

print(mape(y_true, y_pred))
print(wmape(y_true, y_pred))
print(rmse(y_true, y_pred))
print(r2_score(y_true, y_pred))
```

## Clone and run this repository locally

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), clone the repository, and change into the project directory:

```powershell
git clone <repository-url>
cd <repository-folder>
```

Sync the project environment. This creates `.venv` (using the Python requirement in the project) and installs the package and development dependencies, including pytest:

```powershell
uv sync
```

Run the test suite:

```powershell
uv run pytest
```

Run a quick import and calculation check:

```powershell
uv run python -c "from mle_metrics import mape; print(mape([100, 200], [110, 180]))"
```

## Build and publish a release

These steps are for maintainers. Make sure the package name is available on the target index and choose a new version for each release. A version already uploaded to an index cannot be replaced with different files.

Run tests and build the wheel and source distribution:

```powershell
uv run pytest
uv build
```

The distribution files are written to `dist/`. To test the built wheel locally, create a separate environment and install the wheel (adjust the version or filename if needed):

```powershell
uv venv .venv-package-check --python 3.11
uv pip install --python .venv-package-check\Scripts\python.exe .\dist\mle_metrics-0.1.0-py3-none-any.whl
.\.venv-package-check\Scripts\python.exe -c "from mle_metrics import mape; print(mape([100, 200], [110, 180]))"
```

Publish to TestPyPI first. Create a TestPyPI account and API token at [test.pypi.org](https://test.pypi.org/), then run:

```powershell
uv publish --publish-url https://test.pypi.org/legacy/
```

At the prompts, enter `__token__` as the username and paste the TestPyPI API token as the password. Verify by installing from TestPyPI into a fresh environment:

```powershell
uv venv .venv-testpypi --python 3.11
uv pip install --python .venv-testpypi\Scripts\python.exe --index-url https://test.pypi.org/simple/ mle-metrics
.\.venv-testpypi\Scripts\python.exe -c "from mle_metrics import mape; print(mape([100, 200], [110, 180]))"
```

After confirming the test release, create a separate PyPI account/API token and publish to the real PyPI:

```powershell
uv publish
```

Again, use `__token__` as the username and your PyPI API token as the password. TestPyPI and PyPI use separate accounts/tokens, and a TestPyPI upload does not automatically publish to PyPI.

To verify the public release, install it into a fresh environment from PyPI:

```powershell
uv venv .venv-pypi-check --python 3.11
uv pip install --python .venv-pypi-check\Scripts\python.exe mle-metrics
.\.venv-pypi-check\Scripts\python.exe -c "from mle_metrics import mape; print(mape([100, 200], [110, 180]))"
```
