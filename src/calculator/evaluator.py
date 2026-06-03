import ast
import operator
from typing import Union

_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

class ExpressionEvaluator:
    """Safe arithmetic expression evaluator using Python's AST."""

    @staticmethod
    def evaluate(expression: str) -> Union[int, float]:
        """Parse and evaluate an arithmetic expression.

        Args:
            expression: A string containing a valid arithmetic expression.

        Returns:
            The numeric result of the expression.

        Raises:
            ValueError: If the expression is syntactically invalid or contains
                unsupported operations.
        """
        try:
            tree = ast.parse(expression.strip(), mode="eval")
        except SyntaxError:
            raise ValueError("Invalid syntax in expression")
        return ExpressionEvaluator._eval_node(tree.body)

    @staticmethod
    def _eval_node(node: ast.AST) -> Union[int, float]:
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError(f"Unsupported constant type: {type(node.value).__name__}")
        elif isinstance(node, ast.BinOp):
            left = ExpressionEvaluator._eval_node(node.left)
            right = ExpressionEvaluator._eval_node(node.right)
            op_type = type(node.op)
            if op_type not in _OPERATORS:
                raise ValueError(f"Unsupported binary operator: {op_type.__name__}")
            return _OPERATORS[op_type](left, right)
        elif isinstance(node, ast.UnaryOp):
            operand = ExpressionEvaluator._eval_node(node.operand)
            op_type = type(node.op)
            if op_type not in _OPERATORS:
                raise ValueError(f"Unsupported unary operator: {op_type.__name__}")
            return _OPERATORS[op_type](operand)
        else:
            raise ValueError(f"Unsupported syntax node: {type(node).__name__}")
