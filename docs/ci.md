# Continuous integration on this archive fork

GitHub Actions is enabled for the repository.

Active pull-request checks:

- `validate-submission.yaml` — Hub Submission Validation (R) on submission changes
- `validate-config.yaml` — hub configuration validation
- `actionlint.yaml` — workflow lint
- `labeler.yaml` — pull-request labeling
- `cache-hubval-deps.yaml` — dependency cache warm-up

Validation workflows run the test suite via `validate-config.yaml` (the
standard-library contract test in `tests/`) and upstream hub validators where
applicable.

Data-producing upstream workflows (`create-baseline.yaml`,
`create-ensemble.yaml`, `dispatch-ensemble-addition.yaml`,
`dispatch-target-data-update.yaml`, `hubverse-aws-upload.yaml`,
`update-target-data.yaml`) are intentionally left disabled on this archive
fork: it preserves published forecasts and does not run forecast production or
external uploads. The dead-link check and submission-comment workflow remain
available for maintainers.
