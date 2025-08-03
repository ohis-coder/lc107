from collections import deque
# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def levelOrderBottom(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        result = []
        
        if root is None:
            return result

        queue = deque([root])

        while queue:
            level_size = len(queue)
            current_level_nodes = []

            for _ in range(level_size):
                current_node = queue.popleft()
                current_level_nodes.append(current_node.val)

                if current_node.left:
                    queue.append(current_node.left)
                if current_node.right:
                    queue.append(current_node.right)
            result.append(current_level_nodes)
        newResult = result[::-1]
        return newResult
        