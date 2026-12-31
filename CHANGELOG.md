# Changelog

All notable changes to this fork are documented in this file.

## [Unreleased]

### Fixed

- Identify the archive test and manuscript validation workflows in the
  [CI guide](docs/ci.md) and distinguish them from the R validators.
  Explain why the dependency cache job is skipped on this fork.
- Remove the two unused template chapters that duplicated section numbers
  01 and 04. The six configured manuscript sections are unchanged.
- Repinned the archived sample-check commit to a `main`-reachable revision
  (`66e91704bbf4e5761a7be16c8650a44215f566e4`) so `git show` works in a fresh
  clone; the CSV content and SHA-256 are unchanged.
- Clarified that the archive documentation is verified by an automated test
  suite; disabled data-producing upstream workflows are intentionally inactive.

### Added

- `tests/test_example_contract.py`: executes the `docs/example.md` snippet and
  binds `data/forecast-audit.json` facts to repository bytes.
- `pyproject.toml`, `CITATION.cff`, this changelog, `docs/api/README.md`,
  `docs/manuscript/preamble.md`, and `docs/ci.md`.

## [3.0.0]

### Added

- Retained CDC COVID-19 Forecast Hub aggregate forecasts with data-contract
  documentation and a data manuscript.
