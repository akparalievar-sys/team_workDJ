def calculate_total(sales):
    return sum(sales)

def calculate_average(sales):
    if not sales:
        return 0
    return sum(sales) / len(sales)