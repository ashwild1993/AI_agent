from pkg.calculator import Calculator
from pkg.render import format_json_output
import sys

expression = ' '.join(sys.argv[1:])
calculator = Calculator()
result = calculator.evaluate(expression)

if result is not None:
    json_output = format_json_output(expression, result)
    print(json_output)
else:
    print("Invalid expression")