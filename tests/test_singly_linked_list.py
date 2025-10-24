import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))


from singly_linked_list import SinglyLinkedList

lst = SinglyLinkedList()
lst.build_list_forward([5,4,3,2,1])  # final: 1->2->3->4->5
print("After build_list_forward([5..1]):", lst.display())

lst.insertAtEnd(6)
print("After insertAtEnd(6):", lst.display())

lst.insert_after(3, 99)
print("After insert_after(3,99):", lst.display())

lst.delete_first()
print("After delete_first():", lst.display())

lst.delete_last()
print("After delete_last():", lst.display())

lst.delete(99)
print("After delete(99):", lst.display())

lst.insertAtEnd(2); lst.insertAtEnd(2); lst.insertAtEnd(7)
print("Before remove_all(2):", lst.display())
removed = lst.remove_all(2)
print(f"remove_all(2) removed {removed} ->", lst.display())

print("display_reverse_nr():", lst.display_reverse_nr())
