class Solution(object):
    def longestCommonPrefix(self, strs):
        if len(strs) == 1:
            return strs[0]
        else:
            prefix = ""
            for i in range(len(min(strs,key = len))):
                count = 0
                for j in range(len(strs)-1):
                    if strs[j][i] == strs[j+1][i]:
                        count +=1
                        if count == len(strs)-1:
                            prefix = prefix + strs[0][i]
                        
    
                        else:
                            continue
                    else:
                        return prefix
            return prefix
        