import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))


from infix_postfix import ExpressionConverter

conv = ExpressionConverter()
cases = [
    "3 + 4 * 2 / (1 - 5) ^ 2 ^ 3",
    "-(3+4) * 2",
    "A * (B + C) - D / E",
    "12 + -5 * (2 + 3)",
]
vars_ = {"A":2, "B":3, "C":4, "D":10, "E":5}
for expr in cases:
    pf = conv.infix_to_postfix(expr)
    print(f"Infix: {expr}") 
    print("Postfix:", pf)
    try:
        val = conv.evaluate_postfix(pf, vars_)
        print("Value:", val)
    except Exception as e:
        print("Value: <skip>", e)
    print("-"*40)
