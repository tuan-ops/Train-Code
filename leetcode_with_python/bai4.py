# Valid Parentheses
# dùng stack (list) 

class Solution:
    def isValid(self, s: str) -> list:
        barkets = {'(' : ')', '{' : '}', '[' : ']'}
        stack = []
        for c in s:
            if stack and c in barkets and barkets[c] == stack[-1] :
                stack.pop()
            else:
                stack.append(c)
        return len(stack) == 0
result = Solution()
re = result.isValid(s = input())
print(re)
                    