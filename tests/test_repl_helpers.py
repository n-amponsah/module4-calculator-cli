from app.calculator import CalculatorSession, parse_operation, parse_number
from app.main import repl


def test_parse_operation_valid_and_invalid():
    assert parse_operation("add").name == "add"
    assert parse_operation("+").symbol == "+"
    assert parse_operation("nope") is None


def test_parse_number_ok():
    assert parse_number(" 3.5 ") == 3.5


def test_session_history_and_calculate():
    session = CalculatorSession()
    op = parse_operation("mul")
    result = session.calculate(op, 2.0, 4.0)  # type: ignore[arg-type]
    assert result == 8.0
    lines = session.history_lines()
    assert len(lines) == 1
    assert "2.0 * 4.0 = 8.0" in lines[0]


def test_repl_help_then_exit():
    inputs = iter(["help", "exit"])
    outputs = []

    def input_fn(prompt: str) -> str:
        return next(inputs)

    def output_fn(msg: str) -> None:
        outputs.append(msg)

    code = repl(input_fn=input_fn, output_fn=output_fn)
    assert code == 0
    assert any("Commands:" in o for o in outputs)
    assert outputs[-1] == "Goodbye."


def test_repl_invalid_operation_then_exit():
    inputs = iter(["badop", "exit"])
    outputs = []

    def input_fn(prompt: str) -> str:
        return next(inputs)

    def output_fn(msg: str) -> None:
        outputs.append(msg)

    repl(input_fn=input_fn, output_fn=output_fn)
    assert any("Invalid operation" in o for o in outputs)


def test_repl_history_empty_then_exit():
    inputs = iter(["history", "exit"])
    outputs = []

    def input_fn(prompt: str) -> str:
        return next(inputs)

    def output_fn(msg: str) -> None:
        outputs.append(msg)

    repl(input_fn=input_fn, output_fn=output_fn)
    assert any("No history yet." in o for o in outputs)


def test_repl_blank_number_validation():
    inputs = iter(["add", "", "2", "exit"])
    outputs = []

    def input_fn(prompt: str) -> str:
        return next(inputs)

    def output_fn(msg: str) -> None:
        outputs.append(msg)

    repl(input_fn=input_fn, output_fn=output_fn)
    assert any("Both numbers are required." in o for o in outputs)


def test_repl_value_error_number_format():
    inputs = iter(["add", "abc", "2", "exit"])
    outputs = []

    def input_fn(prompt: str) -> str:
        return next(inputs)

    def output_fn(msg: str) -> None:
        outputs.append(msg)

    repl(input_fn=input_fn, output_fn=output_fn)
    assert any("Invalid number format" in o for o in outputs)


def test_repl_zero_division_error():
    inputs = iter(["div", "10", "0", "exit"])
    outputs = []

    def input_fn(prompt: str) -> str:
        return next(inputs)

    def output_fn(msg: str) -> None:
        outputs.append(msg)

    repl(input_fn=input_fn, output_fn=output_fn)
    assert any("division by zero" in o for o in outputs)


def test_repl_successful_calculation_and_history():
    inputs = iter(["add", "5", "7", "history", "exit"])
    outputs = []

    def input_fn(prompt: str) -> str:
        return next(inputs)

    def output_fn(msg: str) -> None:
        outputs.append(msg)

    repl(input_fn=input_fn, output_fn=output_fn)
    assert any("Result: 12.0" in o for o in outputs)
    assert any("5.0 + 7.0 = 12.0" in o for o in outputs)
