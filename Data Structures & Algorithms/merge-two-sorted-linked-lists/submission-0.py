# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = list1
        p2 = list2
        p3 = None
        head = None
        while p1 and p2:
            if p1.val < p2.val:
                node_val = p1.val
                p1 = p1.next
            else:
                node_val = p2.val
                p2 = p2.next
            if head is None:
                p3 = ListNode(node_val)
                head = p3
            else:
                p3.next = ListNode(node_val)
                p3 = p3.next
        while p1:
            if head is None:
                p3 = ListNode(p1.val)
                head = p3
            else:
                p3.next = ListNode(p1.val)
                p3 = p3.next
            p1 = p1.next
        while p2:
            if head is None:
                p3 = ListNode(p2.val)
                head = p3
            else:
                p3.next = ListNode(p2.val)
                p3 = p3.next
            p2 = p2.next
        return head