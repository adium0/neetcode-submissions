class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res =[]
        used=[]

        for i in range(len(strs)):
            if strs[i] in used:
                continue
            temp=[strs[i]]
            d=collections.defaultdict(int)
            used.append(strs[i])
            for j in strs[i]:
                d[j]+=1
            for j in range(i+1,len(strs)):
                d1=collections.defaultdict(int)
                for k in strs[j]:
                    d1[k]+=1
                if d1==d:
                    used.append(strs[j])
                    temp.append(strs[j])
            res.append(temp)
        
        return res