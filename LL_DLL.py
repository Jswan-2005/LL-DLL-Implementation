'''Linked List Implementation'''
class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self, val):
        self.head = Node(val)
        self.size = 1

    def insert(self, val) -> None:
        cur = self.head
        while cur.next != None:
            cur = cur.next
        cur.next = Node(val)
        self.size += 1

    def delete(self, val) -> None:
        if val == self.head.val:
            if self.head.next == None:
                self.head = None
                self.size -= 1
                return
            self.head = self.head.next
            self.size -= 1
            return
        cur = self.head
        while cur.next != None:
            if cur.next.val == val:
                cur.next = cur.next.next
                self.size -= 1
                return
            cur = cur.next
        print("Value not found in LL\n")

    def search(self,val) -> bool:
        if self.head == None:
            return False
        cur = self.head
        while cur.next != None:
            if cur.val == val:
                return True
            cur = cur.next
        if cur.val == val:
            return True
        return False

    def __repr__(self):
        if self.head == None:
            str = "Empty LL\n"
            return str
        cur = self.head
        str = ''
        while cur.next != None:
            str += f"{cur.val} -> "
            cur = cur.next
        str += f"{cur.val}"
        return str

    def __len__(self):
        return self.size

def LL_Test():
    ll = LinkedList(1)
    ll.insert(2)
    ll.insert(3)
    print(ll)
    print(len(ll))
    ll.delete(3)
    ll.delete(2)
    print(ll)


'''Doubly Linked List Implementation'''
class DoublyNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self,val):
        self.head = DoublyNode(val)
        self.tail = None
        self.size = 1

    def insert(self, val) -> None:
       self.size += 1
       if self.head == None:
           self.head = DoublyNode(val)
           return
       if self.tail is None:
            self.tail = DoublyNode(val)
            self.head.next = self.tail
            self.tail.prev = self.head
            return
       new = DoublyNode(val)
       new.prev = self.tail
       self.tail.next = new
       self.tail = new

    def delete(self, val) -> None:
        if val == self.head.val:
            if self.head.next == None:
                self.head = None
                return
            self.head = self.head.next
            self.size -= 1
            return
        cur = self.head
        while cur.next != None:
            if cur.val == val:
                cur.prev.next = cur.next
                cur.next.prev = cur.prev.prev
                self.size -= 1
                return
            cur = cur.next
        if cur.val == val:
            self.size -= 1
            cur.prev.next = None
            if cur.prev != self.head:
                self.tail = cur.prev
            else:
                self.tail = None
            return
        print("Value not found in DLL\n")

    def get_head(self) -> DoublyNode:
        return self.head

    def get_tail(self) -> DoublyNode:
        return self.tail

    def __repr__(self):
        if self.head == None:
            str = "Empty DLL\n"
            return str
        cur = self.head
        str = ''
        while cur.next != None:
            str += f'{cur.val} -> '
            cur = cur.next
        str += f"{cur.val}"
        return str

    def search(self, val) -> bool:
        if self.head == None:
            return False
        cur = self.head
        while cur.next != None:
            if cur.val == val:
                return True
            cur = cur.next
        if cur.val == val:
            return True
        return False

    def __len__(self):
        return self.size

def DLL_Test():
    ll = DoublyLinkedList(1)
    ll.insert(2)
    ll.insert(3)
    print(ll)
    print(len(ll))
    ll.delete(3)
    ll.delete(2)
    print(ll)


if __name__ == '__main__':
    print("Linked List Test")
    LL_Test()
    print()
    print("Doubly Linked List Test")
    DLL_Test()
