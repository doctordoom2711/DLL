class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = node
        node.prev = curr

    def display(self):
        curr = self.head
        print("NULL <-> ", end="")
        while curr:
            print(f"{curr.data} <-> ", end="")
            curr = curr.next
        print("NULL")

dll = DoublyLinkedList()
for val in [1, 2, 3]:
    dll.append(val)

dll.display()