# @title
from itertools import product

def find_best_combinations(stock_length, sizes, top_n=10):
    """
    Brute-force search for best cut combinations.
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


def main():
    # Ask inputs from user
    stock_length = int(input("Enter stock pipe length (mm): "))

    # Automated inputs based on your request
    sizes = [2000, 2500, 3000, 1440, 1140, 940]
    top_n = int(input("Enter how many best combinations to display: "))

    # Find best combos
    results = find_best_combinations(stock_length, sizes, top_n)

    print("\nBest Cutting Combinations:")
    if not results:
        print("No valid combinations found for the given stock length and sizes.")
        return

    for i, (waste, pieces, counts) in enumerate(results, start=1):
        combo = [f"{cnt}×{sz}" for cnt, sz in zip(counts, sizes) if cnt > 0]
        print(f"{i}. Cuts: {', '.join(combo)} | Pieces: {pieces} | Used: {stock_length - waste} | Waste: {waste}")

if __name__ == "__main__":
    main()