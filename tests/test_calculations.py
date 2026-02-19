import pytest

from app.calculation import CalculationFactory
from app.operation import OPERATIONS


@pytest.mark.parametrize(
    "op_key,a,b,expected",
    [
        ("add", 1, 2, 3),
        ("-", 9, 4, 5),
        ("*", 2, 6, 12),
        ("/", 10, 5, 2),
    ],
)
def test_calculation_factory_and_compute(op_key, a, b, expected):
    op = OPERATIONS[op_key]
    calc = CalculationFactory.create(op, float(a), float(b))
    assert calc.compute() == expected
    assert str(calc)


def test_calculation_str_format():
    op = OPERATIONS["+"]
    calc = CalculationFactory.create(op, 2.0, 3.0)
    assert str(calc) == "2.0 + 3.0"
