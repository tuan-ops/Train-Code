# Split Array Largest Sum
# đầu tiên tìm giá trị nhỏ nhất có thể và giá trị lớn nhất có thể thì ta sẽ tìm mid bằng trung bình giữa 2 khoảng
# rồi check xem có thể chia mảng thành bao nhiêu mảng con mà thỏa mãn 
# nếu số mảng con lớn hơn k thì tức giá mid đang quá nhỏ nên phải tách thành nhiều hơn k mảng con
# khi đó phải tăng left lên = mid + 1
# ngược lại nếu ít hơn hoạc = k tức là giá trị vẫn có thể tối ưu nên giảm right = mid
# giá trị cuối cùng left = right = ??
# độ phức tạp là = binary search = O(log(n))
def split(nums : list, k : int):
    left = max(nums)
    right = sum(nums)
    def can_split(max_sum):
        count = 1
        curr = 0
        for num in nums:
            if curr + num > max_sum:
                curr = num
                count += 1
            else :
                curr += num
        return count <= k
    while left < right:
        mid = (left + right) // 2
        if can_split(mid):
            right = mid
        else :
            left = mid + 1
    return right 
print(split([7,2,5,10,8], 2))       