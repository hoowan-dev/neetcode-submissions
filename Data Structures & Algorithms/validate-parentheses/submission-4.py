def isOpening(c) -> bool:
    return c == '(' or c == '{' or c == '['

def isCompliment(l, r) -> bool:
    if l == '(':
        return r == ')'
    if l == '{':
        return r == '}'
    if l == '[':
        return r == ']'
    
    return False

class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) == 1:
            return False

        stack = []
        
        for c in s:
            if isOpening(c):
                stack.append(c)
            else:
                if len(stack) == 0:
                    return False
                corr = stack.pop()
                if not isCompliment(corr, c):
                    return False
        
        return len(stack) == 0