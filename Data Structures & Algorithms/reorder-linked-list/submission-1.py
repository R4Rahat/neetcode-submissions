# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # nodes = []
        # curr = head

        # while curr:
        #     nodes.append(curr)
        #     curr = curr.next

        # i = 0
        # j = len(nodes) - 1

        # while i < j:
        #     nodes[i].next = nodes[j]
        #     i += 1
        #     if i == j:
        #         break
        #     nodes[j].next = nodes[i]
        #     j -= 1

        # nodes[i].next = None

        ### Reverse and Merge
        #1. find the middle using slow and fast pointer
        #2. Reverse the second half
        #3. Merge the two halves

        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        slow.next = None

        prev = None

        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp

        first , second = head, prev

        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2

        



