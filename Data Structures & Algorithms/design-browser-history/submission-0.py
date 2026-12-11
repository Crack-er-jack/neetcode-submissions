class MyListNode:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next
class BrowserHistory:

    def __init__(self, homepage: str):
        self.head = MyListNode(homepage)
        self.tail = self.head
        self.back_steps = 0
        self.forward_steps = 0
        self.cur = self.head
        

    def visit(self, url: str) -> None:
        # print('visiting', url)
        new_page = MyListNode(url, self.cur, None)
        self.cur.next = new_page
        self.tail = new_page
        self.forward_steps = 0
        self.back_steps += 1
        self.cur = self.tail
        # icur = self.head
        # print('forward pass')
        # while icur:
        #     print(icur.val)
        #     icur = icur.next
        # print('backward pass')
        # icur = self.tail
        # while icur:
        #     print(icur.val)
        #     icur = icur.prev
        

    def back(self, steps: int) -> str:
        bsteps = min(steps, self.back_steps)
        for i in range(bsteps):
            # print('backing step', i+1, self.cur.val)
            self.cur = self.cur.prev
            self.back_steps -= 1
            self.forward_steps += 1
        return self.cur.val
        

    def forward(self, steps: int) -> str:
        fsteps = min(steps, self.forward_steps)
        for i in range(fsteps):
            self.cur = self.cur.next
            self.back_steps += 1
            self.forward_steps -= 1
        return self.cur.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)