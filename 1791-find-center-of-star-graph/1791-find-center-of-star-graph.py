class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        count={}
        new_list = []

        for edge in edges:
            for num in edge:
                new_list.append(num)

        for num in new_list:
            if num in count:
                count[num]+=1
            else:
                count[num]=1
        for num,freq in count.items():
            if freq>1:
                return num