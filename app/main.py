from __future__ import annotations

from typing import Callable

from app.calculator import CalculatorSession, HELP_TEXT, parse_number, parse_operation


def repl(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """REPL loop. Returns 0 on normal exit."""
    session = CalculatorSession()
    output_fn("Professional Calculator (type 'help' for commands)")

    while True:
        cmd = input_fn("Operation (add/sub/mul/div, help, history, exit): ").strip().lower()

        if cmd in {"exit", "quit"}:
            output_fn("Goodbye.")
            return 0

        if cmd == "help":
            output_fn(HELP_TEXT)
            continue

        if cmd == "history":
            lines = session.history_lines()
            if not lines:
                output_fn("No history yet.")
            else:
                for line in lines:
                    output_fn(line)
            continue

        op = parse_operation(cmd)
        if op is None:
            output_fn("Invalid operation. Type 'help' to see valid options.")
            continue

        # LBYL: pre-check blank inputs
        raw_a = input_fn("Enter first number: ").strip()
        raw_b = input_fn("Enter second number: ").strip()
        if raw_a == "" or raw_b == "":
            output_fn("Both numbers are required.")
            continue

        try:
            a = parse_number(raw_a)
            b = parse_number(raw_b)
            result = session.calculate(op, a, b)
        except ValueError:
            output_fn("Invalid number format. Please enter numeric values.")
            continue
        except ZeroDivisionError:
            output_fn("Error: division by zero is not allowed.")
            continue

        output_fn(f"Result: {result}")


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(repl())
