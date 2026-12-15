class Solution(object):
    def majorityElement(self, nums):



        n = len(nums)
        visited ={}
        for i in range(n):
            if nums[i] in visited:
                visited[nums[i]] +=1
            else:
                visited[nums[i]] = 1
  
        for key, value in visited.items():
            if value > n//2:
                return key
                break
    
  
    


        