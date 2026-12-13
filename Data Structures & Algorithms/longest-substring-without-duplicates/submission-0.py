class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res=0
        left=0
        seen=set()
        for right in range(1,len(s)):
            if s[right] not in seen:
                seen.add(s[right])
                res=max(res,len(seen))
            else:
                left+=1
        return res
