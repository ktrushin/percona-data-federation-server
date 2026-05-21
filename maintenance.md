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
