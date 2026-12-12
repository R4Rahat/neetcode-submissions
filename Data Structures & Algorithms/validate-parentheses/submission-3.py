class Solution:
    def isValid(self, s: str) -> bool:
        # n = len(s)
        # stack = []

        # for i in range(n//2):
        #     stack.append(s[i])

        # for i in range(n//2,n):
        #     top = stack[-1]
        #     if s[i] == ")" and top == "(":
        #         stack.pop()
        #     elif s[i] == "]" and top == "[":
        #         stack.pop()
        #     elif s[i] == "}" and top == "{":
        #         stack.pop()
        #     else:
        #         return False

        # return not stack

        stack = []

        for i in range(len(s)):
            if stack:
                top = stack[-1]
                if s[i] == ")" and top == "(":
                    stack.pop()
                elif s[i] == "]" and top == "[":
                    stack.pop()
                elif s[i] == "}" and top == "{":
                    stack.pop()
                else:
                    stack.append(s[i])
            else:
                stack.append(s[i])

        if stack:
            return False
        else:
            return True





        