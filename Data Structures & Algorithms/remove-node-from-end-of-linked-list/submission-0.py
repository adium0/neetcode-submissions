# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev=None 
        curr=head

        while curr:
            new=curr.next
            curr.next=prev
            prev=curr
            curr=new
        
        itr=prev

        for i in range(n-1):
            itr=itr.next
        trm=itr.next
        itr.next=trm.next
        trm.next = None

        ccurr=prev
        nprev=None
        while ccurr:
            new=ccurr.next
            curr.next=nprev
            nprev=ccurr
            ccurr=new

        return nprev

        