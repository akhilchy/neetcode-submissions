class Solution(object):
    def isAnagram(self,s,t):

        frequency_s = {}

        for char in s:
            if char in frequency_s:
                frequency_s[char] += 1
            else:
                frequency_s[char] = 1

        frequency_t = {}
        for char in t:
            if char in frequency_t:
                frequency_t[char] += 1
            else:
                frequency_t[char] = 1
        
        a = len(s)
        b = len(t)
        if a == b:
            return frequency_s == frequency_t
        else:
            return False