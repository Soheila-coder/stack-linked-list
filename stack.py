class Node:
    # Node of a singly linked list.
    # Each node contains data & a refrence to the next node.
    def __init__(self, data):
        self.data = data
        self.next = None
        
class Stack:
    # Stack (=LIFO) implementation using linked list.
    def __init__(self):
        self.top = None
        
    
    def is_empty(self):
        return self.top is None
    
    def push(self , data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        
        
    def pop(self):
        if self.is_empty():
            raise Exception('stack is empty')
        value = self.top.data
        self.top = self.top.next
        return value
