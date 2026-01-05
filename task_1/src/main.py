import pulp


def main():
    model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

    lemonade = pulp.LpVariable("Лимонад", lowBound=0, cat="Integer")
    fruit_juice = pulp.LpVariable("Фруктовий сік", lowBound=0, cat="Integer")

    model += lemonade + fruit_juice  # total profit

    model += 2 * lemonade + 1 * fruit_juice <= 100  # water

    model += 1 * lemonade <= 50  # sugar

    model += 1 * lemonade <= 30  # lemons_juice

    model += 2 * fruit_juice <= 40  # fruits_juice

    model.solve()

    print(f"Status: {pulp.LpStatus[model.status]}")
    print(f"Лимонад : {lemonade.varValue} од.")
    print(f"Фруктовий сік : {fruit_juice.varValue} од.")


if __name__ == "__main__":
    main()
