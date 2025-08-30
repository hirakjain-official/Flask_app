from itertools import product

def find_best_combinations(stock_length, sizes, top_n=10):
    """
    Brute-force search for best cut combinations.
    
    Args:
        stock_length (int): Length of the stock pipe in mm
        sizes (list): List of required pipe sizes in mm
        top_n (int): Number of best combinations to return
    
    Returns:
        list: List of tuples (waste, pieces, counts) sorted by best combinations
    """
    max_pieces = stock_length // min(sizes)  # max pieces possible
    best = []

    # Try all combinations of piece counts
    for counts in product(range(max_pieces + 1), repeat=len(sizes)):
        total = sum(c * s for c, s in zip(counts, sizes))
        if total <= stock_length:
            waste = stock_length - total
            pieces = sum(counts)
            if pieces > 0:  # skip empty combo
                best.append((waste, pieces, counts))

    # Sort by least waste, then more pieces
    best.sort(key=lambda x: (x[0], -x[1]))
    return best[:top_n]
