"""Stack ADT (Adapter Pattern over Python list).
Exposes only stack operations per rubric.
Methods: push, pop, peek, is_empty, size
Raises IndexError on underflow for pop/peek.
"""

from __future__ import annotations

class Stack:
    def __init__(self) -> None:
        self._data: list[object] = []

    def push(self, item: object) -> None:
        self._data.append(item)

    def pop(self) -> object:
        if not self._data:
            raise IndexError("pop from empty stack")
        return self._data.pop()

    def peek(self) -> object:
        if not self._data:
            raise IndexError("peek from empty stack")
        return self._data[-1]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def size(self) -> int:
        return len(self._data)

    def __len__(self) -> int:
        return len(self._data)
