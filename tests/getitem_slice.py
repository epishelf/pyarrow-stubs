import pyarrow as pa

from typing_extensions import assert_type


def chunked_array(values: pa.ChunkedArray[pa.Int64Scalar]) -> None:
    assert_type(values[0], pa.Int64Scalar)
    assert_type(values[0:1], pa.ChunkedArray[pa.Int64Scalar])


def array(values: pa.Int64Array) -> None:
    assert_type(values[0], pa.Int64Scalar)
    assert_type(values[0:1], pa.Int64Array)


def buffer(values: pa.Buffer) -> None:
    assert_type(values[0], int)
    assert_type(values[0:1], pa.Buffer)
