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
$ uv lock
$ uv sync
```

## Upgrade a dependency to the latest version
Use `pytest` as an example:
```shell
$ uv add --dev 'pytest>=9.0.3'
```
