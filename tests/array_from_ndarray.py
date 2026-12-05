from typing import Any

import numpy as np
import numpy.typing as npt
import pyarrow as pa

from typing_extensions import assert_type


def ndarray(values: npt.NDArray[np.int32], untyped: np.ndarray) -> None:
    assert_type(pa.array(values), pa.Array[Any])
    assert_type(pa.array(untyped), pa.Array[Any])
    assert_type(pa.array(values, type=pa.int64()), pa.Int64Array)
    assert_type(pa.array(values, type="int64"), pa.Int64Array)


def sequence(ints: list[int], bools: list[bool]) -> None:
    assert_type(pa.array(ints), pa.Int64Array)
    assert_type(pa.array(bools), pa.BooleanArray)
