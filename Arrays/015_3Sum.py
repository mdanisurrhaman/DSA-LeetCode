# class Solution(object):
#     def threeSum(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: List[List[int]]
#         """
#         my_set = set()
#         n = len(nums)

#         for i in range(n):
#             for j in range(i + 1, n):
#                 for k in range(j + 1, n):
#                     if nums[i] + nums[j] + nums[k] ==0:
#                         temp =[nums[i], nums[j], nums[k]]
#                         temp.sort()
#                         my_set.add(tuple(temp))

#         ans = [list(item) for item in my_set]
#         return ans                
                        
class Solution(object):
    def threeSum(self, nums):

        nums.sort()

        ans = []

        n = len(nums)

        for i in range(n - 2):

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = n - 1

            while left < right:

                total = nums[i] + nums[left] + nums[right]

                if total == 0:

                    ans.append([nums[i], nums[left], nums[right]])

                    while left < right and nums[left] == nums[left + 1]:
                        left += 1

                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    left += 1
                    right -= 1

                elif total < 0:
                    left += 1

                else:
                    right -= 1

        return ans                       