# Product of Array Except Self
# tính tích cách giá trị bên trái và phải ngoài chỉ số i trừ chỉ số i
# ý tưởng là tạo 1 mảng output có size = mảng ban đầu có các giá trị = 1
# đầu tiên sẽ lưu tích các giá trị bên trái của từng phần tử
# trong mảng ban đầu
# thứ hai sẽ duyệt từ cuối lên đầu để tính tích các giá trị bên
# phải sau đó nhân vào mảng output
# tóm lại tính tất cả các tích bên trái của từng phần tử
# sau đó nhân với tích bên phải của các phần tử tương ứng
# độ phức tạp sẽ là o(n) n = len(nums)
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int] :
        output = [1] * (len(nums))
        left = 1
        for i in range( len(nums)) :
            output[i] *= left
            left *= nums[i]
        right = 1
        for i in range(len(nums) - 1, -1 , -1 ):
            output[i] *= right
            right *= nums[i]
        return output
res = Solution()
re = res.productExceptSelf([1,2,3,4])
print(re)