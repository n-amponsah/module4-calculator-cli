from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Tuple

from app.calculation import Calculation, CalculationFactory
from app.operation import OPERATIONS, Operation


HELP_TEXT = """Commands:
  add, sub, mul, div  (or +, -, *, /)
  help               Show this help
  history            Show calculation history
  exit               Quit

Usage:
  Choose an operation, then enter two numbers when prompted.
"""


def parse_operation(raw: str) -> Optional[Operation]:
    """LBYL: check if operation exists before using it."""
    key = raw.strip().lower()
    return OPERATIONS.get(key)


def parse_number(raw: str) -> float:
    """EAFP: attempt conversion and let ValueError be handled by caller."""
    return float(raw.strip())


@dataclass
class CalculatorSession:
    """Holds state for a calculator REPL session."""
    history: List[Tuple[Calculation, float]] = field(default_factory=list)

    def add_to_history(self, calc: Calculation, result: float) -> None:
        self.history.append((calc, result))

    def history_lines(self) -> List[str]:
        return [f"{calc} = {result}" for calc, result in self.history]

    def calculate(self, operation: Operation, a: float, b: float) -> float:
        calc = CalculationFactory.create(operation, a, b)
        result = calc.compute()
        self.add_to_history(calc, result)
        return result
