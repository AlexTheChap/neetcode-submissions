class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if c in ('[', '(', '{'):
                stack.append(c)
            else:
                if not stack:
                    return False
                opening = stack.pop()
                match opening:
                    case '[':
                        if c != ']':
                            return False
                    case '(':
                        if c!= ')':
                            return False
                    case '{':
                        if c!= '}':
                            return False
                    case _:
                        return False
        return not stack