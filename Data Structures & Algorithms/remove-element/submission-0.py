class Solution(object):
    def removeElement(self, nums, val):
        result = []
        k =0
        for i in range(len(nums)):
            if nums[i] !=val:
                k = k+1
                result.append(nums[i])

        for i in range(k):
            nums[i] = result[i]


        return k

        