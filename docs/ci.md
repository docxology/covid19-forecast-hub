# Continuous integration on this archive fork

## Archive and manuscript checks

- [`archive-contract.yaml`](../.github/workflows/archive-contract.yaml) runs
  the Python standard-library tests in `tests/` on pull requests targeting
  `main`, pushes to `main` and manual runs. It checks out full Git history so
  the tests can read the archived revision.
- [`manuscript-validation.yml`](../.github/workflows/manuscript-validation.yml)
  checks the [configured manuscript sources](manuscript/config.yaml) on
  pull requests, pushes to `main` and manual runs.

To reproduce these checks, use Python 3.12 at the root of a checkout with
full history. Run the commands in the same order as the list above.

```sh
python -m unittest discover -s tests -p 'test_*.py' -v
python .github/scripts/check_manuscript.py
```

## Hub validation and maintenance

- [`validate-config.yaml`](../.github/workflows/validate-config.yaml) runs
  `hubAdmin::ci_validate_hub_config` in R for changes under `hub-config/**`.
- [`validate-submission.yaml`](../.github/workflows/validate-submission.yaml)
  runs the R submission validator for `model-output/**` and `model-metadata/*`.

Both R workflows apply to pull requests targeting `main`, exclude README
changes and also support manual runs.

`actionlint.yaml` checks workflows on pull requests and pushes to `main`.
`labeler.yaml` labels opened or updated pull requests.

The [dependency cache job](../.github/workflows/cache-hubval-deps.yaml)
is skipped on this fork because it requires `github.repository_owner == 'CDCgov'`.
Upstream, the job runs daily and when a push to `main` or `master` changes
the workflow file.

Data-producing upstream workflows (`create-baseline.yaml`,
`create-ensemble.yaml`, `dispatch-ensemble-addition.yaml`,
`dispatch-target-data-update.yaml`, `hubverse-aws-upload.yaml`,
`update-target-data.yaml`) are intentionally left disabled on this archive
fork: it preserves published forecasts and does not run forecast production or
external uploads. The dead-link check and submission-comment workflow remain
available for maintainers.
