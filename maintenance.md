# Project Maintenance Notes

## Basic Compiling and Testing
```
$ cargo check --all-targets && \
  cargo fmt --all && \
  cargo clippy --no-deps --all-targets -- -D warnings && \
  cargo test
$
$ cargo build
$ uv run pytest pytests/
```

## Upgrade Python to new version
```shell
$ uv python list
$ uv python pin 3.14
$ uv lock --upgrade
$ uv sync
```

## Upgrade a dependency to the latest version
Use `pytest` as an example:
```shell
$ uv add --dev 'pytest>=9.0.3'
```

## Issues
- `pyproject.toml`
  - rething approach for setting `uv_build` version constraints
- `pytests/test_simple_output.py`:
  - in `test_output`/`get_tesxt`, `readline()` will block forever if the process doesn't write
    a newline.  A timeout-aware read (e.g. using select or setting a read timeout) would make
    the test more robust against a hung server.
