# polars port for z/OS

Polars 2.2.0 — the blazingly fast Rust DataFrame library.

## What works

- DataFrame creation, indexing, shape
- Expressions: select, filter, with_columns, col, sum/mean/min/max
- group_by + agg + sort
- Lazy API (non-IO): filter, select, with_columns on in-memory frames
- numpy interop (to_numpy)
- to_dicts, rows, items, item

## Known limitation

File I/O (read_csv, read_parquet, write_csv, write_parquet, sink_*)
routes through polars' async streaming engine which depends on tokio-net
(no z/OS socket API). Use Python-level file readers + DataFrame
construction as a workaround.
