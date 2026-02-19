from __future__ import annotations

from dataclasses import dataclass

from app.operation import Operation


@dataclass(frozen=True)
class Calculation:
    """A single calculation record."""
    operation: Operation
    a: float
    b: float

    def compute(self) -> float:
        return self.operation.func(self.a, self.b)

    def __str__(self) -> str:
        return f"{self.a} {self.operation.symbol} {self.b}"


class CalculationFactory:
    """Factory for creating Calculation objects."""
    @staticmethod
    def create(operation: Operation, a: float, b: float) -> Calculation:
        return Calculation(operation=operation, a=a, b=b)
