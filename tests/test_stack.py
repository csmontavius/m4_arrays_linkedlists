import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))


from stack import Stack

s = Stack()
print("is_empty:", s.is_empty())
for i in [1,2,3]: s.push(i)
print("size after pushes:", s.size())
print("peek:", s.peek())
print("pop:", s.pop())
print("size after pop:", s.size())
