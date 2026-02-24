def calculate_total(prices):
    total_bill = sum(prices)
    return total_bill

def apply_tax(amount):
    tax_amount = amount + ((5/100)*amount)
    return tax_amount
