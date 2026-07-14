"""
LeetCode 104 - Maximum Depth of Binary Tree

Difficulty: Easy

Approach:
- Use recursion
- Find left depth
- Find right depth
- Return 1 + max(leftDepth, rightDepth)

Time Complexity: O(n)
Space Complexity: O(h)
"""

class Solution(object):
    def maxDepth(self, root):

        if root is None:
            return 0

        leftDepth = self.maxDepth(root.left)
        rightDepth = self.maxDepth(root.right)

        return 1 + max(leftDepth, rightDepth)