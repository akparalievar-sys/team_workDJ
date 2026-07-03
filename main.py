sales = [1200, 850, 430, 2100, 1750]

def calculate_total(sales):
    return sum(sales)

def calculate_average(sales):
    if not sales:
        return 0
    return sum(sales) / len(sales)

if __name__ == "__main__":
    print(f"Сумма продаж: {calculate_total(sales)}")
    print(f"Среднее значение: {calculate_average(sales)}")