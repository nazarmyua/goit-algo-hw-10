import matplotlib.pyplot as plt
import scipy.integrate as spi
import numpy as np


def montecarlo_calculation(f, a, b):
    n = 100000
    x = np.random.uniform(a, b, n)
    y = f(x)
    integral = (b - a) * np.mean(y)
    print("Інтеграл методом Монте-Карло: ", integral)


def main():
    # Визначення функції та межі інтегрування
    def f(x):
        return -((x - 2) ** 2) + 4

    a = 0  # Нижня межа
    b = 4  # Верхня межа

    # Створення діапазону значень для x
    x = np.linspace(-2, 6, 400)
    y = f(x)

    # Створення графіка
    fig, ax = plt.subplots()

    # Малювання функції
    ax.plot(x, y, "r", linewidth=2)

    # Заповнення області під кривою
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3)

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")

    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")
    ax.set_title("Графік f(x) = -(x-2)^2 + 4 від " + str(a) + " до " + str(b))

    montecarlo_calculation(f, a, b)
    teoretical_calculation(f, a, b)

    plt.grid()
    plt.show()


def teoretical_calculation(f, a, b):
    result, error = spi.quad(f, a, b)
    print("Інтеграл: ", result, error)


if __name__ == "__main__":

    main()
