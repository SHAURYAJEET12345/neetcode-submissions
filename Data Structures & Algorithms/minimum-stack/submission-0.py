class MinStack:

    def __init__(self):
        self.stack = []
        self.minnum = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minnum:
            self.minnum.append(val)
        else:
            val = min(val, self.minnum[-1])
            self.minnum.append(val)

    def pop(self) -> None:
        self.stack.pop()
        self.minnum.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minnum[-1]
