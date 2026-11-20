class ListNode:

    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def get(self, index: int) -> int:
        curr = self.head

        # Handling empty lists
        if curr is None:
            return -1
        
        # Looping to find the value
        for _ in range(index):
            # Handle too-big numbers
            if curr.next is None:
                return -1
            curr = curr.next
        
        return curr.val


    def addAtHead(self, val: int) -> None:
        new = ListNode(val)

        if self.head is None:
            self.head = self.tail = new
        else:
            self.head.prev = new
            new.next = self.head
            self.head = new

    def addAtTail(self, val: int) -> None:
        new = ListNode(val)
        
        if self.tail is None:
            self.head = self.tail = new
        else:
            self.tail.next = new
            new.prev = self.tail
            self.tail = new

    def addAtIndex(self, index: int, val: int) -> None:
        # Handle index == 0
        if index == 0:
            self.addAtHead(val)
            return
        
        # Set stage for non-0 index values
        curr = self.head

        # Loop covers tail and over-indexing
        for _ in range(index):
            if curr is None:
                return
            curr = curr.next

        if curr is None:
            self.addAtTail(val)
            return

        # Handle valid indexes in the middle
        new = ListNode(val)
        before = curr.prev
        before.next = new
        new.prev = before
        new.next = curr
        curr.prev = new

    def deleteAtIndex(self, index: int) -> None:
        curr = self.head

        for _ in range(index):
            # Invalid index, do nothing
            if curr is None:
                return
            curr = curr.next
        
        # Falls at the end?
        if curr is None:
            return
        
        # Index is at head
        if curr.prev is None:
            self.head = self.head.next
            if self.head is not None:
                self.head.prev = None
                return
            else:
                self.tail = None
                return
        
        # Index is at tail
        if curr.next is None:
            before = curr.prev
            self.tail = before
            before.next = None
            return
            
        # Valid index, so need to drop it
        before = curr.prev
        after = curr.next
        before.next = after
        after.prev = before
        


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)