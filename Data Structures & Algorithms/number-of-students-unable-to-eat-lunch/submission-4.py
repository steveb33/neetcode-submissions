class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = self.prev = None

class Solution:
    def __init__(self):
        self.left = self.right = None

    def rotate(self):
        # Make the double linked list circular
        self.left.prev = self.right
        self.right.next = self.left
        # Move the left and right pointers
        self.left = self.left.next
        self.right = self.right.next
        # Cut the circular connection with the new order
        self.left.prev = None
        self.right.next = None
    
    def enqueue(self, val):
        newNode = ListNode(val)

        if self.left is None and self.right is None:
            self.left = self.right = newNode
        else:
            self.right.next = newNode
            self.right.next.prev = self.right
            self.right = self.right.next
    
    def dequeue(self):
        if self.left == self.right:
            self.left = self.right = None
        else:
            self.left = self.left.next
            self.left.prev = None

    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        line_length = 0
        tracker = 0
        refusals = 0

        # Build the line and add up the tally
        for i in range(len(students)):
            self.enqueue(students[i])
            line_length += 1
        
        while tracker < len(sandwiches):
            if refusals == line_length:
                break
            if line_length == 0:
                break
            if self.left.val == sandwiches[tracker]:
                self.dequeue()
                tracker += 1
                refusals = 0
                line_length -= 1
            else:
                self.rotate()
                refusals += 1
        
        return line_length