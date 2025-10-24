"""SplitEvensOdds: subclass of SinglyLinkedList that splits nodes into evens and odds by re-linking.
Original list becomes empty after split. No new nodes created.
"""
from __future__ import annotations
from typing import Tuple, Optional
from singly_linked_list import SinglyLinkedList, Node

class SplitEvensOdds(SinglyLinkedList):
    def split_even_odd(self) -> Tuple[SinglyLinkedList, SinglyLinkedList]:
        evens = SinglyLinkedList()
        odds = SinglyLinkedList()
        e_tail: Optional[Node] = None
        o_tail: Optional[Node] = None
        cur = self.head
        self.head = None  # empty original as we detach nodes
        while cur:
            nxt = cur.next
            cur.next = None
            container, tail = (evens, 'e') if isinstance(cur.data,int) and cur.data % 2 == 0 else (odds, 'o')
            if container.head is None:
                container.head = cur
                if tail == 'e': e_tail = cur
                else: o_tail = cur
            else:
                if tail == 'e':
                    assert e_tail is not None
                    e_tail.next = cur; e_tail = cur
                else:
                    assert o_tail is not None
                    o_tail.next = cur; o_tail = cur
            cur = nxt
        return evens, odds
