import pytest
import sys
from unittest.mock import patch
from src.calculator.cli import main


def test_main_single_expression(monkeypatch, capsys):
    """Happy path: evaluate a single expression passed as command-line arguments."""
    monkeypatch.setattr(sys, 'argv', ['cli.py', '2', '+', '3'])
    with patch('src.calculator.cli.ExpressionEvaluator.evaluate', return_value=5):
        main()
    captured = capsys.readouterr()
    assert captured.out == "5\n"
    assert captured.err == ""


def test_main_invalid_expression(monkeypatch, capsys):
    """Error path: expression evaluation raises ValueError; should print to stderr and exit(1)."""
    monkeypatch.setattr(sys, 'argv', ['cli.py', 'invalid'])
    with patch('src.calculator.cli.ExpressionEvaluator.evaluate',
               side_effect=ValueError("bad expression")):
        with pytest.raises(SystemExit) as excinfo:
            main()
    assert excinfo.value.code == 1
    captured = capsys.readouterr()
    assert captured.err == "Error: bad expression\n"
    assert captured.out == ""


def test_main_interactive_happy(monkeypatch, capsys):
    """Interactive mode: enter a valid expression, see result, then quit."""
    monkeypatch.setattr(sys, 'argv', ['cli.py'])
    inputs = iter(["2+2", "quit"])
    monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))
    with patch('src.calculator.cli.ExpressionEvaluator.evaluate', return_value=4):
        main()
    captured = capsys.readouterr()
    assert "Calculator CLI. Type 'quit' to exit." in captured.out
    assert "4" in captured.out
    assert captured.err == ""


def test_main_interactive_empty_input(monkeypatch, capsys):
    """Edge case: empty input in interactive mode should be ignored and continue."""
    monkeypatch.setattr(sys, 'argv', ['cli.py'])
    inputs = iter(["", "quit"])
    monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))
    with patch('src.calculator.cli.ExpressionEvaluator.evaluate') as mock_eval:
        main()
    mock_eval.assert_not_called()
    captured = capsys.readouterr()
    assert "Error" not in captured.out
    assert captured.err == ""


def test_main_interactive_keyboard_interrupt(monkeypatch, capsys):
    """Edge case: KeyboardInterrupt in interactive mode should break the loop cleanly."""
    monkeypatch.setattr(sys, 'argv', ['cli.py'])
    def raise_keyboard(prompt=""):
        raise KeyboardInterrupt
    monkeypatch.setattr('builtins.input', raise_keyboard)
    with patch('src.calculator.cli.ExpressionEvaluator.evaluate') as mock_eval:
        main()
    mock_eval.assert_not_called()
    captured = capsys.readouterr()
    # A newline is printed in the except block before breaking
    assert "\n" in captured.out
    assert "Error" not in captured.out
    assert captured.err == ""


def test_main_interactive_expression_error(monkeypatch, capsys):
    """Edge case: expression error in interactive mode prints error but continues."""
    monkeypatch.setattr(sys, 'argv', ['cli.py'])
    inputs = iter(["bad", "quit"])
    monkeypatch.setattr('builtins.input', lambda prompt="": next(inputs))
    with patch('src.calculator.cli.ExpressionEvaluator.evaluate',
               side_effect=ValueError("bad expr")):
        main()
    captured = capsys.readouterr()
    assert "Error: bad expr" in captured.out
    assert captured.err == ""
    # Should not have raised SystemExit
    # The loop exits via "quit", so no exception