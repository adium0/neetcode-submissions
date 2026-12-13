# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev=None 
        curr=head
        length=0

        while curr:
            new=curr.next
            curr.next=prev
            prev=curr
            curr=new
            length+=1
        
        if n==length:
            prev=prev.next

        else:
            itr = prev

            for i in range(n - 2):
                itr = itr.next

            trm = itr.next
            itr.next = trm.next
            trm.next = None


        ccurr=prev
        nprev=None
        while ccurr:
            new=ccurr.next
            ccurr.next=nprev
            nprev=ccurr
            ccurr=new

        return nprev

        