class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        count={}
        for ch in s:
            if ch in count:
                count[ch]+=1
            else:
                count[ch]=1

        values=list(count.values())
        if len(set(values))==1:
            return True
        return False