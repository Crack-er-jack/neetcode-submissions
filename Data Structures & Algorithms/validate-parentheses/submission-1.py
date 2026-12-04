class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        p = {'(':')', '[':']', '{': '}'}
        for c in s:
            if stack != [] and stack[-1] in p and p[stack[-1]] == c:
                stack.pop()
            else:
                stack.append(c)
        return stack == []