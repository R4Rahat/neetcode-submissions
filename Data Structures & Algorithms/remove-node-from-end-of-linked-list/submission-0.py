# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        count = 0
        curr = head
        while curr:
            count+=1
            curr = curr.next
        
        prev_node = head
        next_node = head.next

        i = 0
        curr = head
        nn = count - n

        if count == n:
            return head.next

        while i < nn:
            prev_node = curr
            curr = curr.next
            next_node = curr.next
            i += 1
        
        prev_node.next = next_node

        return head


