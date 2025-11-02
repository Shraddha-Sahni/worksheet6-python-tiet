#Q1
# import numpy as np
# from scipy import stats

# data=np.random.rand(100)
# mean=stats.tmean(data)
# median=np.median(data)
# variance=stats.tvar(data)
# print("Data=",data)
# print("Mean=",mean)
# print("Median=",median)
# print("Variance=",variance)


# Q2
# import numpy as np
# from scipy.fftpack import fft2

# array_2d = np.random.rand(4, 4)
# fft_result = fft2(array_2d)
# print(fft_result)


# Q3
# import numpy as np
# from scipy import linalg

# matrix = np.array([[4, 2], [3, 1]])
# det = linalg.det(matrix)
# inv = linalg.inv(matrix)
# eigvals = linalg.eigvals(matrix)
# print(det, inv, eigvals)


# Q4
# import numpy as np
# from scipy import interpolate

# x = np.linspace(0, 10, 10)
# y = np.sin(x)
# f = interpolate.interp1d(x, y, kind='cubic')
# xnew = np.linspace(0, 10, 40)
# ynew = f(xnew)
# print(ynew)


# Q5
# import numpy as np
# from scipy import signal

# t = np.linspace(0, 1, 500, endpoint=False)
# data = np.sin(2 * np.pi * 7 * t) + signal.square(2 * np.pi * 13 * t)
# b, a = signal.butter(3, 0.05)
# filtered = signal.filtfilt(b, a, data)
# print(filtered)


# Q6
# import numpy as np

# sales = np.random.randint(1000, 5000, size=(12, 4))
# total_sales = np.sum(sales)
# average_sales = np.mean(sales)
# max_sales = np.max(sales)
# monthly_totals = np.sum(sales, axis=1)
# best_month = np.argmax(monthly_totals)
# worst_month = np.argmin(monthly_totals)
# print(total_sales, average_sales, max_sales, best_month, worst_month)


# Q7
# import numpy as np

# marks = np.array([[85, 78, 92, 88],
#                   [79, 82, 74, 90],
#                   [90, 85, 89, 92],
#                   [66, 75, 80, 78],
#                   [70, 68, 75, 85]])
# total_marks = np.sum(marks, axis=1)
# average_marks = np.mean(marks, axis=1)
# subject_wise = np.mean(marks, axis=0)
# top = np.argmax(total_marks)
# bottom = np.argmin(total_marks)
# passing = np.sum(total_marks >= 200) / len(total_marks) * 100
# print(total_marks, average_marks, subject_wise, top, bottom, passing)


# Q8
# import numpy as np
# from scipy.optimize import curve_fit

# def model(t, a, b, c):
#     return a*t**2 + b*t + c

# t = np.array([0, 1, 2, 3, 4, 5])
# v = np.array([2, 3.1, 7.9, 18.2, 34.3, 56.2])
# params, _ = curve_fit(model, t, v)
# print(params)


# Q9
# import numpy as np
# import matplotlib.pyplot as plt

# marks = np.array([[85, 78, 92, 88],
#                   [79, 82, 74, 90],
#                   [90, 85, 89, 92],
#                   [66, 75, 80, 78],
#                   [70, 68, 75, 85]])
# total_marks = np.sum(marks, axis=1)
# average_marks = np.mean(marks, axis=1)
# subject_wise = np.mean(marks, axis=0)
# top = np.argmax(total_marks)
# bottom = np.argmin(total_marks)
# passing = np.sum(total_marks >= 200) / len(total_marks) * 100
# plt.bar(['Arin','Aditya','Chirag','Gurleen','Kunal'], total_marks)
# plt.title('Total Marks of Students')
# plt.show()


# Q10
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.optimize import curve_fit

# def model(t, a, b, c):
#     return a*t**2 + b*t + c

# t = np.array([0, 1, 2, 3, 4, 5])
# v = np.array([2, 3.1, 7.9, 18.2, 34.3, 56.2])
# params, _ = curve_fit(model, t, v)
# v_fit = model(t, *params)
# plt.plot(t, v, 'o', label='Original Data')
# plt.plot(t, v_fit, '-', label='Fitted Curve')
# plt.title('Velocity vs Time')
# plt.xlabel('Time (s)')
# plt.ylabel('Velocity (m/s)')
# plt.legend()
# plt.show()


# Q11
# import numpy as np
# from scipy import stats
# from scipy.interpolate import interp1d
# import matplotlib.pyplot as plt

# years = np.array([2000, 2005, 2010, 2015, 2020])
# population = np.array([50, 55, 70, 80, 90])
# corr, _ = stats.pearsonr(years, population)
# f = interp1d(years, population, kind='linear')
# pop_2008 = f(2008)
# plt.plot(years, population, 'o-', label='Population Data')
# plt.plot(2008, pop_2008, 'ro', label='Estimated 2008')
# plt.title('Population over Years')
# plt.xlabel('Year')
# plt.ylabel('Population (Thousands)')
# plt.legend()
# plt.show()
# print(corr, pop_2008)


# Q12
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy import roots

# coeffs = [3, -5, 2, -8]
# r = np.roots(coeffs)
# x = np.linspace(-3, 3, 400)
# y = 3*x**3 - 5*x**2 + 2*x - 8
# plt.plot(x, y)
# plt.plot(r, 3*r**3 - 5*r**2 + 2*r - 8, 'ro')
# plt.title('Polynomial and Roots')
# plt.xlabel('x')
# plt.ylabel('p(x)')
# plt.grid()
# plt.show()
# print(r)


# Q13
# import time
# import os
# import random
# import string

# sizes = [200, 400, 600, 800, 1000]
# for size in sizes:
#     filename = f'{size}MB.txt'
#     with open(filename, 'w') as f:
#         f.write(''.join(random.choices(string.ascii_letters + string.digits, k=size*1024*1024)))
#     start = time.time()
#     with open(filename, 'r') as f:
#         data = f.read().upper()
#     end = time.time()
#     print(f'{size}MB: {end - start:.2f} seconds')


# Q14
# import numpy as np
# import matplotlib.pyplot as plt
# from scipy.optimize import minimize_scalar

# def f(x):
#     return x**4 - 3*x**3 + 2

# res = minimize_scalar(f)
# x = np.linspace(-2, 3, 400)
# y = f(x)
# plt.plot(x, y)
# plt.plot(res.x, f(res.x), 'ro')
# plt.title('Function and Local Minima')
# plt.xlabel('x')
# plt.ylabel('f(x)')
# plt.grid()
# plt.show()
# print(res.x, f(res.x))


# Q15
# import numpy as np
# from scipy.integrate import odeint
# import matplotlib.pyplot as plt

# def model(theta, t):
#     return [theta[1], -0.2*theta[1] - theta[0]]

# t = np.linspace(0, 20, 500)
# theta0 = [1, 0]
# sol = odeint(model, theta0, t)
# max_disp = np.max(sol[:,0])
# max_time = t[np.argmax(sol[:,0])]
# plt.plot(t, sol[:,0])
# plt.title('Damped Oscillation of Robotic Arm')
# plt.xlabel('Time (s)')
# plt.ylabel('Displacement (rad)')
# plt.grid()
# plt.show()
# print(max_disp, max_time)
