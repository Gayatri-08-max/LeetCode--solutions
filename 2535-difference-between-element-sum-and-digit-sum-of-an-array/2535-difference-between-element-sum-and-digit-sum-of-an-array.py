class Solution(object):
    def differenceOfSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        summ=sum(nums)
        ans=0
        for i in range(len(nums)):
            for j in str(nums[i]):
                ans+=int(j)
        return abs(summ-ans)