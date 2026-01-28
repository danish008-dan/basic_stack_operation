"""
File Name: stack.py

Purpose:
--------
This file contains the implementation of Stack data structure.
Stack follows the LIFO principle (Last In First Out).

Operations supported:
- Push (insert element)
- Pop (remove element)
- Peek (view top element)
- isEmpty (check if stack is empty)

Time Complexity:
----------------
Push: O(1)
Pop:  O(1)
Peek: O(1)

Space Complexity:
-----------------
O(n)
"""


class Stack:
    def __init__(self):
        # Initialize an empty list to store stack elements
        self.stack = []

    def push(self, item):
        # Add an element to the top of the stack
        self.stack.append(item)

    def pop(self):
        # Remove and return the top element of the stack
        if self.is_empty():
            return "Stack is empty"
        return self.stack.pop()

    def peek(self):
        # Return the top element without removing it
        if self.is_empty():
            return "Stack is empty"
        return self.stack[-1]

    def is_empty(self):
        # Check if stack is empty
        return len(self.stack) == 0

    def size(self):
        # Return number of elements in stack
        return len(self.stack)


# ------------------ Example Usage ------------------

s = Stack()

s.push(10)
s.push(20)
s.push(30)

print("Top element:", s.peek())
print("Popped element:", s.pop())
print("Stack size:", s.size())
