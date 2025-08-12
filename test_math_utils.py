import pytest

from math_utils import add, divide, multiply, subtract


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5
    assert subtract(0, 0) == 0


def test_multiply():
    assert multiply(4, 2) == 8
    assert multiply(-1, 3) == -3


def test_divide_normal():
    assert divide(15, 3) == 5
    assert divide(20, 5) == 4


def test_divide_by_zero():
    with pytest.raises(ValueError) as exc:
        divide(5, 0)
    assert "Cannot divide by zero" in str(exc.value)


# --- Uitbreiding met parametrize ---
@pytest.mark.parametrize(
    "a, b, expected", [(1, 2, 3), (-1, -2, -3), (0, 0, 0), (1.5, 2.55, 4.05)]
)
def test_add_multiple_cases(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize("a, b, expected", [(10, 2, 5), (9, 3, 3), (7.5, 2.5, 3.0)])
def test_divide_multiple_cases(a, b, expected):
    assert divide(a, b) == expected
