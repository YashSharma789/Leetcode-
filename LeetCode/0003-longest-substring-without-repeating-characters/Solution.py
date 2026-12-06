class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l=0
        n=len(s)
        res=0
        seen=set()
        for r,x in enumerate(s):
            
            while x in seen:
                seen.remove(s[l])
                l=l+1
            res=max(res,r-l+1)
            seen.add(x)

        return res