# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        minleft = float('inf')
        maxright = float('-inf')
        queue = deque([(root,0)])
        nodes = {}
        while queue:
            node, column = queue.popleft()
            if column not in nodes:
                nodes[column] = [node.val]
            else:
                nodes[column].append(node.val)
            if node.left:
                queue.append((node.left, column - 1))
            if node.right:
                queue.append((node.right, column + 1))
            minleft = min(column, minleft)
            maxright = max(column, maxright)
        res = []
        for i in range(minleft, maxright + 1):
            res.append(nodes[i])
        return res