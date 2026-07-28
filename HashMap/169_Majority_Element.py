class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()

        return nums[len(nums)//2]
    


class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        n = len(nums)

        for num in count:
            if count[num] > n // 2:
                return num
