# Word Break
# tìm từ dài nhất ở trong wordDict lưu vào biến max_w
# để tối ưu thì set(mảng đầu vào) loại bỏ kí
# tự bị lặp lại ở trong mảng 
# duyệt tất cả các kí tự trong s : str
# trong đó sẽ duyệt từ max(0, i - max_w), i
# ý tưởng lấy 1 chuỗi độ dài dài nhất
# xét tất cả các chuỗi con của chuỗi đó xem có 
# trong mảng không sẽ nhiều vị trí lặp lại
# được đánh dấu == True nhưng ta chỉ quan tâm 
# tới vị trí cuối trong mảng dp
# nếu = True tức là thỏa mãn
# độ phức tạp O(n*n)
def wordBreak( s: str, wordDict: list[str]) -> bool:
    n = len(s)
    dp = [False] * (n+1)
    wordSet = set(wordDict)
    dp[0] = True
    max_w = max(len(word) for word in wordSet)
    for i in range(1,n + 1):
        for j in range(max(0, i - max_w), i):
            if dp[j] and s[j : i] in wordSet:
                dp[i] = True
    return dp[n] 
print(wordBreak("aaaaaaa", ["aaaa","aaa"]))