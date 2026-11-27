OPEN = ["(", "[", "{"]

def opposite(s: str) -> str:
    if s == ")":
        return "("
    elif s == "]":
        return "["
    elif s == "}":
        return "{"
    else:
        return ""

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for x in s:
            if x in OPEN:
                stack.append(x)
            else:
                if len(stack) == 0:
                    return False

                if stack[-1] == opposite(x):
                    stack.pop()
                else:
                    return False 

        return len(stack) == 0


        