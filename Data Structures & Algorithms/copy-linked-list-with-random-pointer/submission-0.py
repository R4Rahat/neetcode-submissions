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
        # dummy = Node(0)
        # node = dummy

        # curr = head
        # random = {}
        # while curr:
        #     node.next = Node(curr.val)
        #     random[curr.val] = curr.random

        #     node = node.next
        #     curr = curr.next

        # curr = dummy.next
        # while curr:
        #     curr.random = random[curr.val]
        #     curr = curr.next

        # return dummy.next

        dummy = node = Node(0)

        curr = head
        random_map = {}

        while curr:
            node.next = Node(curr.val)

            random_map[curr] = node.next

            node = node.next
            curr = curr.next

        random_map[None] = None

        curr = head

        while curr:
            random_map[curr].random = random_map[curr.random]
            curr = curr.next

        return dummy.next

        

