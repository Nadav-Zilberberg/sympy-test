import sympy as sp

n = sp.Symbol('n')
from sympy.series.limits import limit
from sympy import series
expr2 = (1 + sp.sin(sp.pi * (2*n)*(1 + 1/(4*n**2))**(1/2) - 2*n*sp.pi))**n
expr2 = expr2.subs((1 + 1/(4*n**2))**(1/2), 1 + 1/(8*n**2))
expr2 = (1 + sp.sin(sp.pi/4/n))**n
print(expr2)
print(sp.limit(expr2, n, sp.oo))