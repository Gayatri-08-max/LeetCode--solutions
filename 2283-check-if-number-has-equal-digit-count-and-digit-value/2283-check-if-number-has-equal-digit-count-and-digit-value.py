class Solution:
    def digitCount(self, num: str) -> bool:
        count={}
        for nos in num:
            no=int(nos)
            if no in count: count[no]+=1
            else: count[no]=1
        for i in range(len(num)):
            if count.get(i,0) != int(num[i]):
                return False
        return True