from sympy import *
from sympy.abc import x

# Rearranged so that one side is zero
f = sin(x**2 + 3) - exp(x) + 5*x**3 - 6*x**2 + 4
df = diff(f, x)

for guess in [-1, 0, 1, 2]:
    x0 = guess
    for i in range(0, 50):
        x1 = x0 - f.subs(x, x0) / df.subs(x, x0)
        x0 = x1.evalf()
    print(f"Starting at {guess}, the solution is x = {x0}")
