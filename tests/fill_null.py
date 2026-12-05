from typing import Any

import pyarrow as pa
import pyarrow.compute as pc

from typing_extensions import assert_type


def python_scalar_fill(values: pa.Int32Array, chunked: pa.ChunkedArray[pa.Int64Scalar]) -> None:
    assert_type(pc.fill_null(values, 0), pa.Int32Array)
    assert_type(pc.fill_null(chunked, 0), pa.ChunkedArray[pa.Int64Scalar])
    assert_type(pc.fill_null(values=values, fill_value=0), pa.Int32Array)


def arrow_fill(
    values: pa.Int32Array,
    chunked: pa.ChunkedArray[pa.Int32Scalar],
    scalar: pa.Int32Scalar,
) -> None:
    assert_type(pc.fill_null(values, values), pa.Int32Array)
    assert_type(pc.fill_null(values, scalar), pa.Int32Array)
    assert_type(pc.fill_null(chunked, values), pa.ChunkedArray[pa.Int32Scalar])
    assert_type(pc.fill_null(scalar, scalar), pa.Int32Scalar)
    # The result takes the shape of the larger operand.
    assert_type(pc.fill_null(values, chunked), pa.ChunkedArray[Any])
    assert_type(pc.fill_null(scalar, chunked), pa.ChunkedArray[Any])
    assert_type(pc.fill_null(scalar, values), pa.Array[Any])
