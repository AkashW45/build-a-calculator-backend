import pytest
from calculator.evaluator import ExpressionEvaluator

class TestExpressionEvaluator:
    def test_addition(self):
        assert ExpressionEvaluator.evaluate("3 + 5") == 8

    def test_subtraction(self):
        assert ExpressionEvaluator.evaluate("10 - 4") == 6

    def test_multiplication(self):
        assert ExpressionEvaluator.evaluate("6 * 7") == 42

    def test_division(self):
        assert ExpressionEvaluator.evaluate("100 / 4") == 25.0

    def test_operator_precedence(self):
        assert ExpressionEvaluator.evaluate("3 + 5 * 2") == 13

    def test_parentheses(self):
        assert ExpressionEvaluator.evaluate("(3 + 5) * 2") == 16

    def test_unary_minus(self):
        assert ExpressionEvaluator.evaluate("-5 + 3") == -2

    def test_power(self):
        assert ExpressionEvaluator.evaluate("2 ** 3") == 8

    def test_division_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            ExpressionEvaluator.evaluate("1 / 0")

    def test_invalid_expression(self):
        with pytest.raises(ValueError, match="Invalid syntax"):
            ExpressionEvaluator.evaluate("2 +")

    def test_unsupported_characters(self):
        with pytest.raises(ValueError, match="Unsupported syntax"):
            ExpressionEvaluator.evaluate("(lambda x: x)(5)")

    def test_float_result(self):
        assert ExpressionEvaluator.evaluate("10 / 3") == 10.0 / 3.0

    def test_nested_parentheses(self):
        assert ExpressionEvaluator.evaluate("((2 + 3) * (4 - 1))") == 15
