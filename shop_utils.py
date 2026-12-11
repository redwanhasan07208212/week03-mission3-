DHAKA_CHARGE = 60
OTHER_CHARGE = 120


def order_total(order):
    total = 0
    for item in order["items"]:
        total += item['price']*item['qty']
    return total

def delivery_charge(district,order_value=0,free_from=None):
    if free_from is not None and order_value >= free_from:
        return 0
    if district == 'Dhaka':
        return DHAKA_CHARGE
    return OTHER_CHARGE
