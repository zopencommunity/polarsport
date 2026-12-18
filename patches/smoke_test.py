import sys
print("Running tests with Python", sys.version.split()[0])
import polars as pl
import numpy as np

print("polars", pl.__version__)
df = pl.DataFrame({"a": [1, 2, 3], "b": ["x", "y", "z"], "c": [1.5, 2.5, 3.5]})
assert df.shape == (3, 3)
assert df.select(pl.col("a").sum()).item() == 6
assert df.filter(pl.col("a") > 1).height == 2
gd = df.group_by("b").agg(pl.col("a").sum()).sort("b").to_dicts()
assert gd == [{"b": "x", "a": 1}, {"b": "y", "a": 2}, {"b": "z", "a": 3}]
lf = df.lazy().filter(pl.col("a") > 1).select(["b", "c"])
assert lf.collect().to_dicts() == [{"b": "y", "c": 2.5}, {"b": "z", "c": 3.5}]
assert df["c"].to_numpy().tolist() == [1.5, 2.5, 3.5]
assert df.to_dicts() == [{"a": 1, "b": "x", "c": 1.5}, {"a": 2, "b": "y", "c": 2.5}, {"a": 3, "b": "z", "c": 3.5}]
print("SMOKE_TOTAL=1 ok")
