
class Solution(object):
    def getConcatenation(self, nums):
        n = len(nums)
        ans = [0]*(2*n)

        for i in range(2*n):
            if i>=n:
                ans[i] = nums[i-n]
            else:
                ans[i] = nums[i]
        
        return ans
        