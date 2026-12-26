class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count={}
        arr=[]
        for bulb in bulbs:
            if bulb in count:
                count[bulb]+=1
            else:
                count[bulb]=1
        for bulb,frequency in count.items():
            if frequency % 2 == 1:
                arr.append(bulb)
                arr.sort()
        return arr
        
        return [] 