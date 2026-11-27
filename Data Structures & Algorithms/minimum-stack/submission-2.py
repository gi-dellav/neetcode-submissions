class MinStack:

    def __init__(self):
        self.stack = []
        self.lowest = 2**31

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val < self.lowest:
            self.lowest = val

    def pop(self) -> None:
        val = self.stack.pop()
        if (val == self.lowest) and val not in self.stack:
            if len(self.stack) == 0:
                self.lowest = 2**31
            else:
                self.lowest = min(self.stack)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.lowest
        
