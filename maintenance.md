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
