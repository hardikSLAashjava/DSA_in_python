class SinglyNode:

  def __init__(self, val,prev =None, next=None):
    self.val = val
    self.next = next
    self.prev = prev

  def __str__(self):
    return str(self.val)
l2 = []
Head = SinglyNode(1)
A = SinglyNode(3)
B = SinglyNode(4)
C = SinglyNode(7)
D = SinglyNode(8)
E = SinglyNode(9)

Head.next = A
A.next = B
B.next = C
C.next = D
D.next = E
E.next = None

# Display linked list - O(n)
def display(head):
  curr = head
  elements = []
  while curr:
    elements.append(str(curr.val))
    curr = curr.next
  print(' -> '.join(elements))



curr = Head
count =1
n = int(input())
while curr:
  if count == n:
    curr = curr.prev
    curr.next = curr.next.next
    break 
  count +=1

display(Head)