class Solution:
    def reverseWords(self, s: str) -> str:
        ans=[]
        for i in s.split():
            ans.append(i)
        left=0
        right=len(ans)-1
        while left < right:
            ans[left],ans[right]=ans[right],ans[left]
            left=left+1
            right=right-1
        return " ".join(ans)