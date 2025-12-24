Q1.
Write a NumPy program that creates a NumPy array of random numbers and uses SciPy to compute the statistical properties (mean, median, variance) of the array.

Q2.
Write a NumPy program to generate a 2D array and perform a discrete Fourier transform using SciPy's fftpack module.

Q3.
Write a NumPy program that creates a NumPy array and uses SciPy to solve a linear algebra problem. For example, finding the determinant, inverse, and eigenvalues of a matrix.

Q4.
Write a NumPy program to generate a set of data points using NumPy and perform interpolation using SciPy's interpolate module.

Q5.
Write a NumPy program to create a time series dataset and apply SciPy's signal processing functions to filter the data.

Q6.
Simulate sales data for a small retail store for 12 months and 4 products. Analyze the data and perform basic statistical operations like total sales, average sales, maximum sales, etc. Determine the best and worst performing months based on the sales data.

Q7.
Analyze the marks of students across multiple subjects. Generate and analyze data including total marks, average marks, subject-wise performance, and identify top and bottom performers. Determine the passing percentage and generate insights based on students' performance.
| Student Name | Math | Physics | Chemistry | English |
|--------------|------|---------|-----------|---------|
| Arin         | 85   | 78      | 92        | 88      |
| Aditya       | 79   | 82      | 74        | 90      |
| Chirag       | 90   | 85      | 89        | 92      |
| Gurleen      | 66   | 75      | 80        | 78      |
| Kunal        | 70   | 68      | 75        | 85      |

Q8.
You are provided with velocity data over time modeled by a quadratic function v(t)=at^2+bt+c. Use SciPy's curve fitting to determine the constants a,b,c.
| Time (Seconds) | 0   | 1   | 2   | 3   | 4   | 5   |
|----------------|-----|-----|-----|-----|-----|-----|
| Velocity (m/s) | 2   | 3.1 | 7.9 | 18.2| 34.3| 56.2|


Q9.
Same as Q7, but also generate plots to visualize student performance.
| Student Name | Math | Physics | Chemistry | English |
|--------------|------|---------|-----------|---------|
| Arin         | 85   | 78      | 92        | 88      |
| Aditya       | 79   | 82      | 74        | 90      |
| Chirag       | 90   | 85      | 89        | 92      |
| Gurleen      | 66   | 75      | 80        | 78      |
| Kunal        | 70   | 68      | 75        | 85      |

Q10.
Same as Q8, but also plot the original velocity data and the fitted curve in one plot with all features.
| Time (Seconds) | 0   | 1   | 2   | 3   | 4   | 5   |
|----------------|-----|-----|-----|-----|-----|-----|
| Velocity (m/s) | 2   | 3.1 | 7.9 | 18.2| 34.3| 56.2|


Q11.
Given population data over years:
- Calculate Pearson’s correlation coefficient.
- Estimate the population in 2008 using linear interpolation or regression.
- Write Python code using SciPy and plot the result.
| S. No. | Year | Population (in thousands) |
|--------|------|----------------------------|
| 1      | 2000 | 50                         |
| 2      | 2005 | 55                         |
| 3      | 2010 | 70                         |
| 4      | 2015 | 80                         |
| 5      | 2020 | 90                         |


Q12.
Given the polynomial p(x)=3x^3-5x^2+2x-8:
- Use SciPy to find its roots.
- Plot the polynomial from x=-3 to x=3 and mark the roots.

Q13.
Compare performance (time taken) of Python programs:
- Convert 200MB, 400MB, 600MB, 800MB, and 1000MB text files to uppercase.
- Generate random text files of these sizes, convert to uppercase, measure time, and plot.

Q14.
Given the function f(x)=x^4-3x^3+2:
- Use SciPy to find the local minima.
- Plot the function over x=[-2,3] and mark the local minima.

Q15.
A robotic arm joint is modeled by a damped oscillatory system:
\frac{d^2\theta }{dt^2}+0.2\frac{d\theta }{dt}+\theta =0
Initial Conditions:
- \theta (0)=1 rad
-  rad/s
Tasks:
- Use SciPy's odeint to solve the system for t=0 to 20 sec.
- Use NumPy arrays to handle the time vector and solutions.
- Plot the solution \theta (t) using Matplotlib.
- Find the maximum displacement and the time at which it occurs using NumPy.
- Comment: What does the damping coefficient 0.2 imply for robotic joint motion?
