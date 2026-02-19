from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict


@dataclass(frozen=True)
class Operation:
    """Represents a supported arithmetic operation."""
    name: str
    symbol: str
    func: Callable[[float, float], float]


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    # EAFP: let ZeroDivisionError happen, handle it in REPL
    return a / b


OPERATIONS: Dict[str, Operation] = {
    "add": Operation("add", "+", add),
    "+": Operation("add", "+", add),
    "sub": Operation("subtract", "-", subtract),
    "subtract": Operation("subtract", "-", subtract),
    "-": Operation("subtract", "-", subtract),
    "mul": Operation("multiply", "*", multiply),
    "multiply": Operation("multiply", "*", multiply),
    "*": Operation("multiply", "*", multiply),
    "div": Operation("divide", "/", divide),
    "divide": Operation("divide", "/", divide),
    "/": Operation("divide", "/", divide),
}
