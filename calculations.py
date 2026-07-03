def calculate_total(sales):
    return sum(sales)

def calculate_average(sales):
    if not sales:
        return 0
    return sum(sales) / len(sales)

def find_max_sale(sales):
    return max(sales)

def find_min_sale(sales):
    return min(sales)
    
    