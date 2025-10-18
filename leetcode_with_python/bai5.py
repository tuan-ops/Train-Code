# Palindromic Substrings
# dynamic : o(n*n)
class Solution:
    def countSubstrings(self, s: str) -> int:
        def check(s: str):
            return s == s[::-1]
        n = len(s)
        dp = [0]*(n+1)
        dp[0] = 1
        dp[1] = 1
        for i in range(2, n+1) :
            for j in range(1,i + 1) :
                if check(s[i-j : i]) :
                    dp[i] += 1
            dp[i] += dp[i-1]
        return dp[n]
    # o(m) < o(n*n)
    def countSubstrings1(self, s: str) -> int:
        n = len(s)
        l, r = 0, 0
        count = 0
        for i, c in enumerate(s):
            l = r = i
            count += 1
            while r + 1 < n and s[r+1] == c :
                count += 1
                r += 1
            while l > 0 and r + 1 < n and s[l-1] == s[r+1] :
                count += 1
                l -= 1
                r += 1
        return count 
result = Solution()
re = result.countSubstrings(s = input())
print(re)