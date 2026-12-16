# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()    
        current = dummy 

        first = l1
        second = l2 
        carry = 0

        while first or second or carry:

            val1 = first.val if first else 0
            val2 = second.val if second else 0

            total = val1 + val2 + carry 
            
            digit = total % 10 

            carry = total // 10

            current.next = ListNode(digit)
            current = current.next 

            if first:
                first = first.next 

            if second:
                second = second.next 

            
        return dummy.next



