# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prevN = None
        currN = head

        while True:
            # Reject empty
            if currN == None:
                break
            
            # Swap
            nextN = currN.next
            currN.next = prevN
            prevN = currN
            currN = nextN # or currN.next

        
        return prevN