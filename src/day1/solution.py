from collections import Counter
from functools import reduce
from operator import mul, itemgetter

def get_input(path):
    with open(path, "r") as f:
        return f.read().splitlines()

if __name__ == "__main__":
    input_raw = get_input("input.txt")
    result = reduce(mul, map(lambda tup: int(itemgetter(0)(tup)), Counter(input_raw).most_common(3)), 1)
    print(result)