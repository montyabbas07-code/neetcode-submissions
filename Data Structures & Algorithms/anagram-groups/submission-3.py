class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        num = len(strs)
        if num < 2:
            return [strs]
        mydict = {}
        s = {}
        for i in range(num):
            for j in range(len(strs[i])):
                if strs[i][j] not in mydict.keys():
                    mydict[strs[i][j]] = 1
                else:
                    mydict[strs[i][j]] += 1
                
            key = frozenset(mydict.items())
            if key not in s.keys():
                s[key] = [strs[i]]
            else:
                s[key].append(strs[i])
            mydict = {}
        return list(s.values())

