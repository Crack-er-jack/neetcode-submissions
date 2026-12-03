class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        def x(x_val):
            stack.append(x_val)
        def plus():
            prev1 = stack.pop()
            prev2 = stack.pop()
            stack.append(prev2)
            stack.append(prev1)
            stack.append(prev1 + prev2)
        def D():
            prev = stack[-1]
            stack.append(2 * prev)
        def C():
            stack.pop()
        for op in operations:
            if op == '+':
                plus()
            elif op == 'D':
                D()
            elif op == 'C':
                C()
            else:
                x(int(op))
        return sum(stack)