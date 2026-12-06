class Solution(object):
    def sortList(self, head):
        if head is None:
            return None
        value = [] 
        current = head
        while current is not None:
            value.append(current.val)
            current = current.next
        value.sort()
        current = head
        for i in value:
            current.val = i
            current = current.next
        return head  