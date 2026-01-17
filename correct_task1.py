def calculate_average_order_value(orders):
    if not orders:
        return 0.0

    total = 0.0
    valid_count = 0

    for order in orders:
        if not isinstance(order, dict):
            continue
        if "status" not in order or "amount" not in order:
            continue
        if order["status"] != "cancelled":
            try:
                amount = float(order["amount"])
                if amount < 0:  # skip negative amounts (refunds/credits not included in AOV)
                    continue
                total += amount
                valid_count += 1
            except (TypeError, ValueError):
                continue

    if valid_count == 0:
        return 0.0

    return total / valid_count
