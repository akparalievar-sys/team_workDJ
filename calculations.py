def calculate_total(sales):
    return sum(sales)

def calculate_average(sales):
    if not sales:
        return 0
    return sum(sales) / len(sales)


def find_max_sale(sales):
    if not sales:
        return None
    return max(sales)
max_sale = find_max_sale(sales)

print(max_sale)

def find_min_sale(sales):
    if not sales:
        return None
    return min(sales)
min_sale = find_min_sale(sales)

print(min_sale)
    