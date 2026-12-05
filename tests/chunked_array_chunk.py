import pyarrow as pa

from typing_extensions import assert_type


def chunk(values: pa.ChunkedArray[pa.Int64Scalar]) -> None:
    assert_type(values.chunk(0), pa.Array[pa.Int64Scalar])
