import pytest
from src.calculator.evaluator import ExpressionEvaluator

class TestExpressionEvaluator:
    """Tests for ExpressionEvaluator static method evaluate."""

    def test_evaluate_simple_addition(self):
        """Happy path: simple addition."""
        result = ExpressionEvaluator.evaluate("1 + 2")
        assert result == 3

    def test_evaluate_complex_expression(self):
        """Happy path: complex expression with parentheses and precedence."""
        result = ExpressionEvaluator.evaluate("2 * (3 + 4) - 5 / 2")
        assert result == pytest.approx(11.5)

    def test_evaluate_unary_minus(self):
        """Edge case: unary minus with addition."""
        result = ExpressionEvaluator.evaluate("-5 + 3")
        assert result == -2

    def test_evaluate_with_whitespace(self):
        """Edge case: expression surrounded by whitespace."""
        result = ExpressionEvaluator.evaluate("   1   +   2   ")
        assert result == 3

    def test_evaluate_invalid_syntax(self):
        """Error path: incomplete expression."""
        with pytest.raises(ValueError, match="Invalid syntax in expression"):
            ExpressionEvaluator.evaluate("1 + ")

    def test_evaluate_unsupported_operator(self):
        """Error path: binary operator not in allowed set."""
        with pytest.raises(ValueError, match="Unsupported binary operator"):
            ExpressionEvaluator.evaluate("1 | 2")