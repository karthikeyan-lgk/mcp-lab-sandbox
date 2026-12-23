def line_total(price, qty):
    return round(price * qty, 1)


def cart_total(lines):
    return sum(line_total(p, q) for p, q in lines)
