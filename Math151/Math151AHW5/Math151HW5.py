import numpy as np
import math
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

x0 = 2

def f(x):
    return x**2*(math.log(x))

def fPrime(x):
    return 2*x*math.log(x) + x

def forwardDiff(x, h):
    return (f(x+h) - f(x)) / h

def error(x, h):
    return abs(forwardDiff(x,h) - fPrime(x))

errors = []
inputs = []
min = 5
print("\n\n")
for i in range(1, 16):
    h = 10**(-i)
    approx = forwardDiff(x0, h)
    real = fPrime(x0)
    e = error(x0, h)  
    inputs.append(h)
    errors.append(e)
    if e < min:
        min = e
        minindex = i
    print(f"h = 10^-{i:<3}  =>   f'(x) ~ {approx:<1.10f}    error = {e:<1.10e}")

print(f"\nminimum error: {min:.8e} at h = 10^-{minindex} \n\n")

x_vals = []
e_vals = []
for i in range(0,200):
    x_vals.append(10**(-(minindex - 1 + 0.01*i)))
    e_vals.append(error(x0, x_vals[i]))


def error_plot(x_data, y_data, title, type):
    plt.figure(figsize=(6, 4))
    plt.scatter(x_data, y_data, color='red', marker= type, label='Data Points')
    plt.xscale('log')
    plt.yscale('log')
    plt.xlabel('h value')
    plt.ylabel('error')
    plt.title(title)
    plt.legend()
    plt.grid(True, which="both", linestyle="--", linewidth=0.5)
    plt.show()

error_plot(inputs, errors, "Error from h = (0.1 , 10^-15)", 'o')
error_plot(x_vals, e_vals, "Error from h = (10^-9, 10^-7)", '.')