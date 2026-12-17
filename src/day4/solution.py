import re
from collections import deque

def get_input():
    with open('input.txt') as f:
        return f.read().strip().splitlines()


def matches(pattern: str, actual: str):
    truncated_len = len(actual) // len(pattern)
    guess = (
        pattern * truncated_len + pattern[:len(actual) - len(pattern) * truncated_len]
    )
    return bool(re.search(actual.replace("?", "."), guess))

def compute_distance(actual: str):
    dq = deque([''])
    while deque:
        curr = dq.pop()
        for letter in 'roygbiv':
            pattern = curr + letter
            if matches(pattern, actual):
                return len(pattern)
            dq.appendleft(pattern)
    return len(actual)


def next_char_works_with_prefix_at_guessed_distance(prefix: str, next_char: str, guessed_distance: int, actual_str: str) -> bool:
    for position in range(len(prefix), len(actual_str), guessed_distance):
        if actual_str[position] == '?':
            continue
        if actual_str[position] != next_char:
            return False
    return True

def distance_works(guessed_distance: int, actual_str):
    stack = [('', 0)]
    while stack:
        prefix, position = stack.pop()
        for character in 'roygbiv':
            if next_char_works_with_prefix_at_guessed_distance(prefix, character, guessed_distance, actual_str):
                stack.append((prefix + character, position + 1))
                if position + 1 >= guessed_distance:
                    return True
    return False

def part1():
    return sum(map(compute_distance, get_input()))

def part2():
    barcode = "".join(get_input())
    for guessed_distance in range(1, len(barcode)):
        if distance_works(guessed_distance, barcode):
            return guessed_distance
    raise RuntimeError("Bad implementation")


if __name__ == "__main__":
    print(part1())
    print(part2())
