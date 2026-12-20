# polars port for z/OS

Polars 2.2.0 — the blazingly fast Rust DataFrame library.

## System Requirements

- **z/OS 2.5 or later** on z13 (or better) hardware
- **Python 3.12** — the IBM system Python at `/usr/lpp/IBM/cyp/v3r12/pyz`
  (or an equivalent zopen Python 3.12)
- **numpy** (zopen) — required for numpy interop; `zopen install polars`
  pulls this in automatically as a runtime dependency
- **Runtime libraries** (declared as zopen runtime deps, installed
  automatically with the pax): lz4, zstd, zoslib

> **LIBPATH note**: the extension DLL (`_polars_runtime.abi3.so`) must be
> able to find numpy/lz4/zstd/zoslib at load time. If you install via
> `zopen install`, the packaged `.env` handles this. If you install the
> wheel manually with pip, source the zopen environment or set:
> ```
> export LIBPATH=<polars>/_polars_runtime_64:$NUMPY_HOME/lib:$LZ4_HOME/lib:$ZSTD_HOME/lib:$ZOSLIB_HOME/lib:$LIBPATH
> ```

## Installation

### Option 1: via zopen (recommended)

```bash
zopen install polars
```

### Option 2: pip install the wheel

```bash
pip install https://github.com/zopencommunity/polarsport/releases/download/STABLE_polarsport_14122026/polars-2.2.0-cp312-abi3-os390_29_00_8561.whl
```

## Usage

```python
import polars as pl

df = pl.DataFrame({"a": [1, 2, 3], "b": ["x", "y", "z"], "c": [1.5, 2.5, 3.5]})

# All in-memory operations run at full native Rust speed:
df.filter(pl.col("a") > 1).group_by("b").agg(pl.col("c").sum())
```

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
(no z/OS socket API for Rust). These operations raise a clear error.

### Workaround

Read files through Python and hand the data to polars for the heavy
lifting — all the compute still runs at native Rust speed:

```python
import csv
import polars as pl

with open("data.csv") as f:
    rows = list(csv.DictReader(f))
df = pl.DataFrame(rows)

df.group_by("region").agg(pl.col("amount").sum())
```
