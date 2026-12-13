class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt={}
        for i in nums:
            if i not in cnt:
                cnt[i]=1
            else:
                cnt[i]+=1
        res=[]
        big=len(nums)
        while(k>0):
            for i in cnt:
                if(cnt[i]==big and i not in res):
                    res.append(i)
                    cnt[i]=0
                    k-=1
            big-=1
        return res