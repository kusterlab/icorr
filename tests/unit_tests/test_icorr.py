import numpy as np
import pytest
from icorr import icorr

def test_drop_nan_basic():
    x = [1, np.nan, 3, 4]
    y = [1, 2, np.nan, 4]

    x_out, y_out = icorr.drop_nan(x, y)

    assert np.array_equal(x_out, np.array([1, 4]))
    assert np.array_equal(y_out, np.array([1, 4]))

def test_drop_nan_no_nans():
    x = [1, 2, 3]
    y = [4, 5, 6]

    x_out, y_out = icorr.drop_nan(x, y)

    assert np.array_equal(x_out, np.array(x))
    assert np.array_equal(y_out, np.array(y))

def test_drop_nan_all_nans():
    x = [np.nan, np.nan]
    y = [1, np.nan]

    x_out, y_out = icorr.drop_nan(x, y)

    assert x_out.size == 0
    assert y_out.size == 0

def test_drop_nan_mismatched_lengths():
    x = [1, 2, np.nan]
    y = [1, 2]

    with pytest.raises(ValueError):
        icorr.drop_nan(x, y)