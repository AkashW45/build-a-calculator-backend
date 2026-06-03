import pytest
import calculator
from calculator import ExpressionEvaluator, main
import types

def test_expression_evaluator_importable():
    assert ExpressionEvaluator is not None

def test_main_importable():
    assert main is not None

def test_expression_evaluator_is_class():
    assert isinstance(ExpressionEvaluator, type)

def test_main_is_function():
    assert isinstance(main, types.FunctionType)

def test_all_contains_expected_symbols():
    assert calculator.__all__ == ["ExpressionEvaluator", "main"]

def test_import_missing_raises():
    with pytest.raises(ImportError):
        from calculator import NonExistentSymbol