class ListNode:
    def __init__(self, url: str):
        self.url = url
        self.prev = None
        self.next = None

class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = ListNode(homepage)
        self.homepage.prev = self.homepage.next = None
        self.curr = self.homepage

    def visit(self, url: str) -> None:
        new = ListNode(url)
        self.curr.next = new
        new.prev = self.curr
        self.curr = new
        return

    def back(self, steps: int) -> str:
        for _ in range(steps):
            if self.curr.prev is None:
                return self.curr.url
            else:
                self.curr = self.curr.prev
        
        return self.curr.url

    def forward(self, steps: int) -> str:
        for _ in range(steps):
            if self.curr.next is None:
                return self.curr.url
            else:
                self.curr = self.curr.next
        
        return self.curr.url


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)