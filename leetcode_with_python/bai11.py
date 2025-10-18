# Aggressive Cows
def aggressiveCows(stalls : list, k : int):
    stalls.sort()
    n = len(stalls)
    l = 0
    r = n - 1
    def check(mid : int, k : int, n : int):
        cnt = 0
        while cnt < n and k >= 0:
           cnt += mid
           k -= 1
        return cnt > n 
    mid = (l + r) // 2
    if check(mid,k,n):
        r = mid
    else :
        l = mid + 1
    return stalls[mid]
print(aggressiveCows([1,2,4,8,9],3)) 
        