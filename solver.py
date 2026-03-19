from sympy import symbols, solve, diff, integrate, sympify, factor

x = symbols('x')

def solve_arithmetic(expr_str):
    try:
        text = expr_str.lower()
        text = text.replace("plus", "+").replace("minus", "-")
        text = text.replace("times", "*").replace("divided by", "/")
        text = text.replace("squared", "**2").replace("cubed", "**3")
        text = text.replace("^", "**")

        result = sympify(text)
        return float(result) if result.is_number else result
    except Exception as e:
        return f"Could not evaluate: {e}"

def solve_equation(expr):
    try:
        expr = sympify(expr)
        solutions = solve(expr, x)
        factored = factor(expr)
        return solutions, factored
    except:
        return "Invalid expression", None

def derivative(expr):
    try:
        return diff(sympify(expr), x)
    except:
        return "Invalid expression"

def integral(expr):
    try:
        return integrate(sympify(expr), x)
    except:
        return "Invalid expression"