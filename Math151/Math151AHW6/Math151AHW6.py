import numpy as np
import math
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

x0 = .5
N = 50
residualLimit = 10**(-5)

def g(x):
    return (2*math.pi)**(-0.5)*math.exp(-x**2/2)

def f(x):
    sum = 0
    h = x/N
    for i in range(1,N):
        sum += g(i*h)
    return (h/2)*(g(0)+2*sum+g(x)) - 0.45

def newtons(x):
    return x - f(x)/g(x)

def runNewtons(x):
    print(f"\n\n")
    answers = [x]
    iterations = 0
    print(f"{iterations})   {answers[-1]:.5f}")
    while iterations < 100:
        curr_x = answers[-1]
        if abs(f(curr_x)) < residualLimit:
            break
        new_x = newtons(curr_x)
        answers.append(new_x)
        iterations += 1
        print(f"{iterations})   {answers[-1]:.5f}")
    print(f"\niterations: {iterations}")
    print(f"answer: {answers[-1]:.5f} \n\n")

runNewtons(x0)
