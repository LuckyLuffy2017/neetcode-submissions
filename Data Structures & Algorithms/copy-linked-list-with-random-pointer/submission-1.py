"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        nodeMapping = {}
        dummyhead = head
        while dummyhead:
            nodeMapping[dummyhead] = Node(dummyhead.val, None, None)
            dummyhead = dummyhead.next
        dummyhead = head
        res = nodeMapping[dummyhead]
        respointer = res
        while dummyhead:
            res.next = nodeMapping[dummyhead.next] if dummyhead.next in nodeMapping else None
            res.random = nodeMapping[dummyhead.random] if dummyhead.random in nodeMapping else None
            res = res.next
            dummyhead = dummyhead.next
        return respointer
        