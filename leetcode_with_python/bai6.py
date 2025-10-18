# Container With Most Water
# dùng 2 con trỏ và tham lam
# độ phức tạp o(n*n)
class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1
        max_ar = 0
        while l < r :
            dist = r - l
            if height[l] < height[r] :
                max_ar = max(max_ar, dist * height[l])
                l += 1
            else :
                max_ar = max(max_ar, dist * height[r])
                r -= 1
        return max_ar
# có thể là o(1)và o(m) < o(n*n)
    def maxArea1(self, height: list[int]) -> int:
        n = len(height)
        maxar = 0
        l = 0
        r = n - 1
        mh = max(height)
        # điều kiện dừng ở đây là sẽ tính diện tích tốt nhất đạt được
        # tại thời điểm l và r tức là lấy giá trị max nhân
        # với r - l và khi diện tích được tính lớn hơn diện
        # tích tốt nhất này thì trả về 
        while mh * (r - l) > maxar :
            if height[l] < height[r] :
                area = (r - l) * height[l]
            else :
                area = (r - l) * height[r]
            if area > maxar :
                maxar = area
        return maxar
result = Solution()

re = result.maxArea1([1,1])
print(re)