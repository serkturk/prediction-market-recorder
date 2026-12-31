def best_usable_bid(bids, min_quantity):
    """
    Returns (price, quantity) for the highest-priced bid with at least
    min_quantity contracts, or None if there isn't one.

    bids: list of [price, quantity] pairs, both strings, lowest price first
    min_quantity: a number, like 10
    """

    for bid in reversed(bids):
        price = float(bid[0])
        quantity = float(bid[1])

        if quantity >= min_quantity:
            return (price, quantity)
        
    return None