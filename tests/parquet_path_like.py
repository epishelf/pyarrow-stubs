import os

from pathlib import Path, PurePath

import pyarrow as pa
import pyarrow.parquet as pq


def path_like(path: os.PathLike[str], paths: list[os.PathLike[str]], table: pa.Table) -> None:
    pq.write_table(table, path)
    pq.ParquetFile(path)
    pq.ParquetWriter(path, table.schema)
    pq.ParquetDataset(path)
    pq.ParquetDataset(paths)
    pq.read_table(path)
    pq.read_table(paths)
    pq.read_pandas(path)
    pq.read_metadata(path)
    pq.read_schema(path)
    pq.write_metadata(table.schema, path)
    pq.write_to_dataset(table, path)


def path_like_lists(pure: list[PurePath], mixed: list[str | Path]) -> None:
    pq.read_table(pure)
    pq.read_table(mixed)
    pq.ParquetDataset(pure)
    pq.ParquetDataset(mixed)


def str_and_path(path: str, paths: list[Path]) -> None:
    pq.ParquetFile(path)
    pq.ParquetFile(paths[0])
    pq.read_table(paths)
    pq.ParquetDataset(paths)
