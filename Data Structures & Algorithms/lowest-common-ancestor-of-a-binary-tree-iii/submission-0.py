"""
# Definition for a Node.
class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None
        self.parent = None
"""

class Solution:
    def lowestCommonAncestor(self, p: 'Node', q: 'Node') -> 'Node':
        initp = p
        initq = q
        if not p or not q:
            return None
        while p != q:
            if not p.parent:
                p = initq
            else:
                p = p.parent
            if not q.parent:
                q = initp
            else:
                q = q.parent
        return p