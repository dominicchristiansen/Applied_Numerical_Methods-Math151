import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

def f(x):
    return 1 / (1 + 25 * x**2)

def equally_spaced_nodes(N):
    return np.linspace(-1, 1, N)

def chebyshev_nodes(N):
    return np.cos((2 * np.arange(N) + 1) * np.pi / (2 * N))

def least_squares_error(y_true, y_pred):
    return np.sum((y_true - y_pred) ** 2)

#1000 pts for calculating least squared for error
def plot_interpolations(N_values):
    x = np.linspace(-1, 1, 1000)
    y = f(x)

    for N in N_values:
        # eq spaced nodes
        x_eq = equally_spaced_nodes(N)
        y_eq = f(x_eq)
        
        # chebyshev nodes
        x_cheb = chebyshev_nodes(N)
        y_cheb = f(x_cheb)
        
        # cubic spline interpolation
        spline = CubicSpline(x_eq, y_eq, bc_type='clamped')
        
        #for each method create the function and calculate its error
        # lagrange pt1
        poly_eq = np.polyval(np.polyfit(x_eq, y_eq, N-1), x)
        error_eq = least_squares_error(y, poly_eq)
        # lagrange pt2
        poly_cheb = np.polyval(np.polyfit(x_cheb, y_cheb, N-1), x)
        error_cheb = least_squares_error(y, poly_cheb)
        # Cubic spline interpolation
        spline_interp = spline(x)
        error_spline = least_squares_error(y, spline_interp)





        #plotting
        plt.plot(x, y, label='f(x) = 1 / (1+25x^2)', color='black')
        plt.plot(x, poly_eq, label=f'Eq Spaced Lagrange (e={error_eq:.2f})', color='red')
        plt.plot(x, poly_cheb, label=f'Cheb Lagrange (e={error_cheb:.3f})', color='green')
        plt.plot(x, spline_interp, label=f'Cubic Spline (e={error_spline:.4f})', color='blue')
        plt.legend(loc='best')
        plt.title(f'N={N}')
        plt.xlabel('x')
        plt.ylabel('P(x)')
        plt.grid(True)
        plt.ylim(-0.5, 1.75)
        plt.show()

N_values = [7, 11, 20]
plot_interpolations(N_values)
