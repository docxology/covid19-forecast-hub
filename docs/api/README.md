# Archive interfaces

This repository is a data archive; its public interfaces are files, not a
Python package API.

| Surface | Contract |
| --- | --- |
| `model-output/<model>/<reference-date>-<model>.csv` | Hubverse model-output quantile forecasts. |
| `target-data/` | Target observations and time-series artifacts. |
| `hub-config/` | Task identifiers, model metadata schema, and admin configuration. |
| `docs/example.md` | Runnable standard-library check of one archived baseline forecast. |
| `tests/test_example_contract.py` | Automated contract test for the example snippet and `data/forecast-audit.json`. |

Run the interface check with:

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
```

`data/forecast-audit.json` records the pinned source revision, path, SHA-256,
and verified summary counts used by the manuscript and sample check.
