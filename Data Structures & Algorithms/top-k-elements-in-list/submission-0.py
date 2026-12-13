class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res=[]

        d=collections.defaultdict(int)
        for i in nums:
            d[i]+=1

        for i in range(len(nums),0,-1):
            for j in d:
                if d[j]==i and k!=0:
                    res.append(j)
                    k-=1   

        return res
