"""

a sub -number of a given number is a value that can be devide from the given number by 
deleting some (not all) or no  digits whithout changing  the order of the remaining digits.

given two non - negative integer N and K, your task is to return the sub-number of N 
which is greater than K and is also dosets to K.


Note: K will be always less than N.
Input Specification:
input1 : An integer value denoting a non-negative integer N. input2: An integer value denoting a non-negative integer K.
Output Specification:
Return an integer value representing the sub-number of N which is greater than is also closest to K.
Example 1:
input1 : 123
input2: 14
Output : 23

"""

class Solution(object):
    def closestSubNumber(self, N, K):
        digits = str(N)
        answer = None

        def generate(index, current):
            nonlocal answer

            if index == len(digits):
                if current:
                    num = int(current)

                    if num > K:
                        if answer is None or num < answer:
                            answer = num
                return

            generate(index + 1, current)
            generate(index + 1, current + digits[index])

        generate(0, "")

        return answer


# Test
obj = Solution()

input1 = 123
input2 = 14

print(obj.closestSubNumber(input1, input2))