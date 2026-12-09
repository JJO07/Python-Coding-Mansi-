import numpy as np
import sympy as sp

data = np.loadtxt("input.csv", delimiter=",")

a1 = data[0, 0]
a2 = data[1, 0]
a3 = data[2, 0]
a4 = data[3, 0]
a5 = data[4, 0]

x = sp.Symbol("x")
f = a1 * sp.cos(a2 * x + a3) + a4 * sp.exp(-a5 * x)

# PART A

# i. f(7)
print("f(7) =", f.subs(x, 7))

# ii. second derivative
d2f = sp.diff(f, x, 2)
print("second derivative =", d2f)

# iii. integral from pi to 2*sqrt(10)
result = sp.integrate(f, (x, sp.pi, 2 * sp.sqrt(10)))
print("integral =", result)


# PART B

A = data[:, 1:6]

# i. A^4
A4 = np.linalg.matrix_power(A, 4)
print("A^4 =")
print(A4)

# ii. determinant
detA = np.linalg.det(A)
print("det(A) =", detA)

# iii. inverse
if detA != 0:
    Ainv = np.linalg.inv(A)
    print("A^-1 =")
    print(Ainv)
else:
    print("A is singular, so it has no inverse")

# iv and v. eigenvalues and eigenvectors
values, vectors = np.linalg.eig(A)
print("Eigenvalues of A =", values)
print("Eigenvectors of A (each column is one eigenvector) =")
print(vectors)
