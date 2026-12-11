class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        n = len(nums)
        for i in range(n):
            if nums[i] in seen:
                return [seen[nums[i]],i]
            else:
                comp = target - nums[i]
                seen[comp] = i
            


            
