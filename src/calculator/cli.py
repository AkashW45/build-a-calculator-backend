import sys
from .evaluator import ExpressionEvaluator

def main():
    """CLI entry point for the calculator."""
    if len(sys.argv) > 1:
        # Evaluate expression passed as argument
        expr = " ".join(sys.argv[1:])
        try:
            result = ExpressionEvaluator.evaluate(expr)
            print(result)
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Interactive mode
        print("Calculator CLI. Type 'quit' to exit.")
        while True:
            try:
                line = input("> ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if line.lower() in ("quit", "exit"):
                break
            if not line:
                continue
            try:
                result = ExpressionEvaluator.evaluate(line)
                print(result)
            except ValueError as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    main()
