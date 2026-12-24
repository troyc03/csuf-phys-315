#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec 21 00:08:31 2026

@author: troy
"""

import numpy as np
import sympy as sp

ps = sp.pi
pn = np.pi

print(ps, pn)
print(ps**2+3)
print(pn**2+3)

# Algebra
x = sp.Symbol('x')
y = sp.Symbol('y')
z = sp.Symbol('z')
print(sp.expand((2*x*z)**3))
print(sp.expand((x-1)*(x-3)))
print(sp.simplify((x**2-2*x-3)/(x-3)))

# Calculus 
print(sp.limit(sp.sin(x) / x, x, 0))
print(sp.limit(x, x, sp.oo))
print(sp.diff(sp.cos(x), x))
print(sp.series(sp.cos(x), x))
print(sp.series(sp.exp(x), x, 2, 6)) # Taylor expansion about x=2 with n=5
print(sp.integrate(sp.exp(-x), (x, 0, sp.oo))) # Integrate exp(-x) from 0 to oo
print(sp.integrate(sp.exp(x), (x, 0, sp.oo))) # Integrate exp(x) with same bounds

# Linear systems of equations
sol1 = sp.solve((x + 5*y - 2, -3*x+6*y - 15), (x, y))
print(sol1)
sol2 = sp.solve((x + 3*y - 2, -2*x+5*y - 20), (x, y))
print(sol2)

# Linear algebra
a, b = sp.symbols('a b')
coo = sp.Matrix([[1, a], [b, 1]])
print(coo)
print(coo + coo)
print(sp.transpose(coo + coo))
print(coo.subs([(a, 3), (b, 4)])) # Subs works for all above