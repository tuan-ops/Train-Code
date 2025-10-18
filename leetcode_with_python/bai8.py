# Minimum Window Substring
class Solution:
    def minWindow(self, s : str, t : str) -> str:
        if not s or not t or len(t) > len(s): return ""
        start = 0
        end = 0
        start_index = 0
        min_w = float('inf')
        count = 0
        mp = [0] * 128
        n = len(s)
        for ch in t:
            mp[ord(ch)] += 1
            count += 1
        while end < n:
            if mp[ord(s[end])] > 0:
                count -= 1
            mp[ord(s[end])] -= 1
            end += 1
            while count == 0:
                if end - start < min_w:
                    start_index = start
                    min_w = end - start
                # có 2 trường hợp muốn rút gọn start
                # s[start] thuộc vào t thì khi mà bỏ qua tìm 
                # chuỗi chứa mới trong s thì tăng count lên bởi
                # count đại diện số phần tử của t
                # còn nếu không bỏ qua khôi phục lại dict mp
                if mp[ord(s[start])] == 0:
                    count += 1
                mp[ord(s[start])] += 1
                start += 1
        return "" if min_w == float('inf') else s[start_index: start_index + min_w]
result = Solution()
re = result.minWindow('ADOBECODEBANC', 'ABC')
print(re)
                        
            