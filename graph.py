import numpy as np
import plotly.graph_objects as go
from sympy import sympify, lambdify, symbols, solve

x = symbols('x')

def plot_graph(expr):
    try:
        expr = sympify(expr)
        f = lambdify(x, expr, "numpy")

        x_vals = np.linspace(-10, 10, 200)
        y_vals = f(x_vals)

        y_vals = np.where(np.abs(y_vals) > 1e10, np.nan, y_vals)

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_vals, y=y_vals, mode='lines', name='f(x)'))

        roots = solve(expr, x)

        vertex = None
        try:
            a = expr.coeff(x, 2)
            b = expr.coeff(x, 1)
            if a != 0:
                vertex_x = -b / (2 * a)
                vertex_y = expr.subs(x, vertex_x)
                vertex = (vertex_x, vertex_y)
        except:
            pass

        return fig, roots, vertex

    except:
        return None, None, None