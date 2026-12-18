import re
from abc import ABC, abstractmethod
from collections import deque
from dataclasses import dataclass
from functools import reduce
from typing import final, override, Literal, Final, Iterable


def get_input():
    with open("input.txt") as f:
        return f.read().strip()


@dataclass(frozen=True)
class Operation(ABC):
    @abstractmethod
    def apply(self, value: int) -> int: ...

    @abstractmethod
    @override
    def __str__(self) -> str: ...


@final
@dataclass(frozen=True)
class Multiply(Operation):
    factor: int

    @override
    def apply(self, value: int) -> int:
        return value * self.factor

    @override
    def __str__(self) -> str:
        return f"*{self.factor}"


@final
@dataclass(frozen=True)
class AppendDigit(Operation):
    digit: int

    @override
    def apply(self, value: int) -> int:
        if not value:
            return self.digit
        return int(f"{value}{self.digit}")

    @override
    def __str__(self) -> str:
        return str(self.digit)


@final
@dataclass(frozen=True)
class Divide(Operation):
    divisor: int

    @override
    def apply(self, value: int) -> int:
        return value // self.divisor

    @override
    def __str__(self) -> str:
        return f"/{self.divisor}"


@final
@dataclass(frozen=True)
class Replace(Operation):
    pattern: str
    replacement: str

    @override
    def apply(self, value: int) -> int:
        return int(str(value).replace(self.pattern, self.replacement))

    @override
    def __str__(self) -> str:
        return f"{self.pattern}->{self.replacement}"


@final
@dataclass(frozen=True)
class ToOctal(Operation):
    @override
    def apply(self, value: int) -> int:
        return int(oct(value)[2:])

    @override
    def __str__(self) -> str:
        return "oct"


@final
@dataclass(frozen=True)
class Backspace(Operation):
    @override
    def apply(self, value: int) -> int:
        digits = str(value)
        if len(digits) <= 1:
            return 0
        return int(digits[:-1])

    @override
    def __str__(self) -> str:
        return "bksp"


def parse_operations(inp: str):
    operations: list[Operation] = []
    for match_str in re.findall("\\[.*?]", inp):
        match match_str:
            case str() if m := re.fullmatch("\\[\\*(\\d)]", match_str):
                operations.append(Multiply(int(m.group(1))))
            case str() if m := re.fullmatch("\\[/(\\d)]", match_str):
                operations.append(Divide(int(m.group(1))))
            case str() if m := re.fullmatch("\\[(\\d)->(\\d)]", match_str):
                operations.append(Replace(m.group(1), m.group(2)))
            case str() if m := re.search("\\d", match_str):
                operations.append(AppendDigit(int(m.group())))
            case str() if match_str == "[oct]":
                operations.append(ToOctal())
            case str() if match_str == "[bksp]":
                operations.append(Backspace())
    return operations


def stringify_ops(operations: Iterable[Operation]) -> str:
    if not operations:
        return "empty"
    return " ".join(f"[{op}]" for op in operations)


LIMIT: Final[Literal[3]] = 3


def part1(inp: str):
    operations = parse_operations(inp)
    dq: deque[tuple[Operation, ...]] = deque(
        (op,)
        for op in filter(lambda op: isinstance(op, AppendDigit | Replace), operations)
    )
    seen_sums, num_operations = set(), 0
    while dq:
        seq = dq.pop()
        result: int = reduce(lambda value, operation: operation.apply(value), seq, 0)
        num_operations += 1
        if result in seen_sums:
            continue
        seen_sums.add(result)
        if (len(seq)) == LIMIT:
            continue
        for op in operations:
            dq.appendleft(seq + (op,))
    print(f"{num_operations=}")
    return sum(seen_sums)


def get_next_result_if_feasible(value: int, operation: Operation) -> int | None:
    result = operation.apply(value)
    if len(str(result)) > 4:
        return None
    return result


def part2(inp: str):
    operations = parse_operations(inp)
    dq: deque[tuple[tuple[Operation, ...], int]] = deque(
        ((op,), op.apply(0))
        for op in filter(lambda op: isinstance(op, AppendDigit | Replace), operations)
    )
    seen_sums, num_operations = set(), 0
    while dq:
        seq, result = dq.pop()
        num_operations += 1
        if result in seen_sums:
            continue
        seen_sums.add(result)
        for op in operations:
            next_result = get_next_result_if_feasible(result, op)
            if next_result is None:
                continue
            dq.appendleft((seq + (op,), next_result))
    print(f"{num_operations=}")
    return sum(seen_sums)


if __name__ == "__main__":
    print(part1(get_input()))
    print(part2(get_input()))
