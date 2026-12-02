class SinglyNode:
    
    def __init__(self, val,next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return str(self.val)


head = tail = SinglyNode(1)
A = SinglyNode(2)
B = SinglyNode(3)
C = SinglyNode(4)

head.next = A
A.next = B
B.next = C

def display(head):
    curr = head
    elements = []
    while curr:
        elements.append(str(curr.val))
        curr = curr.next
    print(" -> ".join(elements))


display(head)
    
