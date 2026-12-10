class Solution(object):
    def isAnagram(self, s, t):
        
        a = len(s)
        b = len(t)
        s_sorted = sorted(s)
        t_sorted = sorted(t)
        if a==b:
            status = True
            for i in range(a):
                j = i
                if s_sorted[i] != t_sorted[j]:
                    status = False
                    return status
            return status
        else:
            return False
                    
            
        

