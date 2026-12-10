class MyListNode:
    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next
class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0
        

    def get(self, index: int) -> int:
        if index < 0 or index >= self.length:
            return -1
        cur = self.head
        i = 0
        while cur:
            if i == index:
                return cur.val
            i += 1
            cur = cur.next
        return self.tail.val


    def addAtHead(self, val: int) -> None:
        if self.head is None:
            self.head = MyListNode(val)
            self.tail = self.head
            self.length = 1
        else:
            newHead = MyListNode(val, self.head)
            self.head = newHead
            self.length += 1
        

    def addAtTail(self, val: int) -> None:
        if self.tail is None:
            self.tail = MyListNode(val)
            self.head = self.tail
            self.length = 1
        else:
            newTail = MyListNode(val)
            self.tail.next = newTail
            self.tail = newTail
            self.length += 1
        

    def addAtIndex(self, index: int, val: int) -> None:
        if 0 <= index <= self.length:
            if index == 0:
                self.addAtHead(val)
            elif index == self.length:
                self.addAtTail(val)
            else:
                cur = self.head
                prev = None
                i = 0
                while i < index:
                    prev = cur
                    cur = cur.next
                    i += 1
                newNode = MyListNode(val, cur)
                prev.next = newNode
                self.length += 1
                
        

    def deleteAtIndex(self, index: int) -> None:
        if 0 <= index < self.length:
            if index == 0:
                self.head = None
                self.tail = None
                self.length = 0
            else:
                cur = self.head
                prev = None
                i = 0
                while i < index:
                    prev = cur
                    cur = cur.next
                    i += 1
                prev.next = cur.next
                if index == self.length - 1:
                    self.tail = prev
                self.length -= 1
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)