# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        cycled = False

        while True:
            if (slow == None) or (fast == None) or (fast.next == None):
                break

            slow = slow.next
            fast = fast.next.next

            if (slow == None) or (fast == None):
                break

            if (slow.val == fast.val):
                cycled = True
                break

        return cycled