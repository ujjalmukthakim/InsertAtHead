class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

    
def insertAtHead(head,data):
    new_node=Node(data)
    new_node.next=head
    return new_node
    

a=Node(10)
b=Node(20)
c=Node(30)

a.next=b
b.next=c

head=a

current=head

while current:
    print(current.data)
    current=current.next


head=insertAtHead(head,1)

current=head

while current:
    print(current.data)
    current=current.next