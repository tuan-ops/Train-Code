# Decode Ways
# ý tưởng chính bài này là lập trình động 
# bài toán bé -> bài toán lớn
# ở đây sẽ bóc tách từ từ chuỗi số 
#  22615 2 22 6 26 1 61 5 15
# tức là cần 2 biến số để lưu số có 1 và 2 chữ số >= 1 và <=26
# cần 1 mảng dp (thường bài lt động n cũng cần) thì mảng này
# sẽ lưu số lượng số 1 và 2 mà chuỗi số con có thể tách và thỏa
# mãn điều kiện rồi sẽ cộng dồn lên thì đây cũng phải có điều kiện 
# đầu vào là dp[0] = 1, dp[1] = 1
# bởi chuỗi số nào số đầu là 1 số thỏa mãn nên sẽ là 1 và số 
# có 2 chữ số đầu tiên cũng thế thì sẽ tính chính nó là = 1
# cộng dồn lên đến n sẽ thu được kết quả 
# độ phức tạp sẽ thấp o(n-1) sấp xỉ O(n)
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        if n == 0 : return 0
        dp = [0]*(n+1)
        dp[0] = 1
        dp[1] = 1
        for i in range(2, n + 1) :
            one = int(s[i - 1])
            two = int(s[i-2 : i])
            if 1 <= one <= 9 :
                dp[i] += dp[i-1]
            if 10 <= two <= 26 :
                dp[i] += dp[i-2]
        return dp[n]
        
        