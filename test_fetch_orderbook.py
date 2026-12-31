from fetch_orderbook import best_usable_bid

no_bids = [["0.8200", "1152.00"], ["0.8300", "679.00"], ["0.8400", "0.01"]]

assert best_usable_bid(no_bids, 10) == (0.83, 679.0)
assert best_usable_bid(no_bids, 5000) is None
assert best_usable_bid([], 10) is None

print("All tests passed")