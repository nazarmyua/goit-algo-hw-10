# README

## Task 1: Production Optimization (Linear Programming)

This task solves a simple production optimization problem using **PuLP**.

### Objective
Maximize total production of:
- **Лимонад (Lemonade)**
- **Фруктовий сік (Fruit Juice)**

### Constraints
- Water: `2 * lemonade + 1 * fruit_juice ≤ 100`
- Sugar: `lemonade ≤ 50`
- Lemon juice: `lemonade ≤ 30`
- Fruit juice: `2 * fruit_juice ≤ 40`
- All variables are non-negative integers.

### Optimal Solution
- Лимонад: **30 units**
- Фруктовий сік: **20 units**

---

## Task 2: Numerical Integration

This task computes the integral of the function:

\[
f(x) = -(x - 2)^2 + 4, in [0, 4]
\]

### Methods Used
- **Monte Carlo integration**
- **SciPy `quad` integration**

### Results
- Monte Carlo result: `10.643712755168261`
- SciPy `quad` result: `10.666666666666668`

The results are consistent, with small deviation due to the stochastic nature of the Monte Carlo method.
