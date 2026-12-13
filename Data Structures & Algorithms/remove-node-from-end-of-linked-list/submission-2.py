class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        prev = None
        curr = head
        length = 0

        # Reverse
        while curr:
            new = curr.next
            curr.next = prev
            prev = curr
            curr = new
            length += 1

        # Removing the head of reversed list
        if n == length:
            prev = prev.next

        else:
            itr = prev

            # Move to node BEFORE the one we want to remove
            for i in range(n - 2):
                itr = itr.next

            trm = itr.next
            itr.next = trm.next
            trm.next = None

        # Reverse back
        ccurr = prev
        nprev = None

        while ccurr:
            new = ccurr.next
            ccurr.next = nprev
            nprev = ccurr
            ccurr = new

        return nprev