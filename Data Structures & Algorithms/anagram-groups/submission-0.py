class Solution(object):
    def groupAnagrams(self, strs):
        result = {}


        for i in range(len(strs)):
            a = "".join(sorted(strs[i]))

            if a not in result:

                result[a] = []

            result[a].append(strs[i])
        return list(result.values())