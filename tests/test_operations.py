import pytest

from app.operation import add, subtract, multiply, divide, OPERATIONS


@pytest.mark.parametrize(
    "func,a,b,expected",
    [
        (add, 2, 3, 5),
        (subtract, 10, 4, 6),
        (multiply, 3, 5, 15),
        (divide, 8, 2, 4),
    ],
)
def test_operation_functions(func, a, b, expected):
    assert func(a, b) == expected


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)


def test_operations_mapping_has_aliases():
    assert OPERATIONS["add"].symbol == "+"
    assert OPERATIONS["+"].name == "add"
    assert OPERATIONS["/"].name == "divide"
