"""Deterministic BotArena bidding strategy.
Rules: 30 orders, 1-5 capacity each, ceiling 8-28, start 24 capacity,
cost 3/unit, lowest valid bid wins, seats swapped replay.
Strategy: value capacity by remaining scarcity; bid cost + margin that
shrinks as capacity becomes abundant relative to remaining orders.
Never bid at/below cost, never above ceiling, skip if capacity short.
"""
def bid(order, capacity_left, orders_left):
    units, ceiling = order["units"], order["ceiling"]
    if units > capacity_left:
        return None
    cost = 3 * units
    if ceiling <= cost:
        return None
    scarcity = capacity_left / max(1, orders_left)  # units per remaining order
    # abundant capacity -> thin margin to win volume; scarce -> fat margin
    margin_ratio = 0.12 if scarcity > 1.2 else 0.30 if scarcity > 0.7 else 0.55
    price = cost + max(1, round((ceiling - cost) * margin_ratio))
    return min(price, ceiling)
