# longest substring without repeating characters
# sử dụng 1 set thêm dần giá trị vào, nếu gặp 1 giá trị đã tồn tại trong set
# thì sẽ remove giá trị đầu tăng left lên và lấy size của set trước khi xóa
# từ đó sẽ có chuỗi max giống nhau
# độ phức tạp O(len(s) * len(se)) se bị thay đổi liên tục
# xấu nhất vẫn là o(len(s) * len(s))
class Solution :
    def lengthOflongestSubstring(self, s : str) -> int :
        left = max_sub = 0
        se = set()
        for right in range(len(s)) :
            while s[right] in se :
                se.remove(s[left])
                left += 1
            se.add(s[right])
            max_sub = max(max_sub, right-left + 1)
        return max_sub
result = Solution()
x = result.lengthOflongestSubstring(s = input())
print(x)