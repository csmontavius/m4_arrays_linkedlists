"""Singly Linked List for Module 4.
Implements insertion, deletion, traversal, remove_all, and non-recursive reverse display using a stack.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Optional, Iterable

try:
    from stack import Stack
except Exception:
    class Stack:
        def __init__(self): self._d=[]
        def push(self,x): self._d.append(x)
        def pop(self):
            if not self._d: raise IndexError("pop from empty")
            return self._d.pop()
        def is_empty(self): return not self._d

@dataclass
class Node:
    data: Any
    next: Optional['Node'] = None

class SinglyLinkedList:
    def __init__(self) -> None:
        self.head: Optional[Node] = None

    def build_list_forward(self, items: Iterable[Any]) -> None:
        self.head = None
        for x in items:
            self.head = Node(x, self.head)

    def insertAtEnd(self, value: Any) -> None:
        n = Node(value)
        if self.head is None:
            self.head = n; return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = n

    def insert_after(self, target: Any, value: Any) -> bool:
        cur = self.head
        while cur:
            if cur.data == target:
                cur.next = Node(value, cur.next)
                return True
            cur = cur.next
        return False

    def delete_first(self) -> bool:
        if self.head is None: return False
        self.head = self.head.next
        return True

    def delete_last(self) -> bool:
        if self.head is None: return False
        if self.head.next is None:
            self.head = None; return True
        prev, cur = None, self.head
        while cur.next:
            prev, cur = cur, cur.next
        if prev: prev.next = None
        return True

    def delete(self, value: Any) -> bool:
        prev, cur = None, self.head
        while cur:
            if cur.data == value:
                if prev is None: self.head = cur.next
                else: prev.next = cur.next
                return True
            prev, cur = cur, cur.next
        return False

    def remove_all(self, value: Any) -> int:
        count = 0
        while self.head and self.head.data == value:
            self.head = self.head.next; count += 1
        prev = self.head
        cur = self.head.next if self.head else None
        while cur:
            if cur.data == value:
                prev.next = cur.next
                count += 1
                cur = prev.next
            else:
                prev, cur = cur, cur.next
        return count

    def display(self) -> str:
        vals = []
        cur = self.head
        while cur:
            vals.append(str(cur.data)); cur = cur.next
        return " -> ".join(vals) if vals else "<empty>"

    def display_reverse_nr(self) -> str:
        st = Stack()
        cur = self.head
        while cur:
            st.push(cur.data); cur = cur.next
        vals = []
        while not st.is_empty():
            vals.append(str(st.pop()))
        return " -> ".join(vals) if vals else "<empty>"
