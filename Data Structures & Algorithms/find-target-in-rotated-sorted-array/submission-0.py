class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l=0
        r=len(nums)-1
        res=-1

        while l<=r:
            m=(l+r)//2
            
            if nums[l]<=nums[m]:
                l=m+1
            else:
                r=m
            if nums[m]==target:
                return m

        return res