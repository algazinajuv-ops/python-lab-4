class Stack:

    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)
    
    def peek(self):
        if not self.items:
            raise IndexError("Stack is empty")
        return self.items[-1]

    def pop(self):
        if not self.items:
            raise IndexError("Stack is empty")
        return self.items.pop()

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return bool(self.items)