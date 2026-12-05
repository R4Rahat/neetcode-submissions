# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None or head.next is None:
            return False
        
        i = head
        j = head.next

        while i != j:
            if j is None or j.next is None:
                return False
            i = i.next
            j = j.next.next

        return True
        