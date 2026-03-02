class Node:
    def _init_(self,data):
        self.data=data
        self.next=None

class SinglyLinkedList:
    def _init_(self):
        self.head=None
    def traverse(self):
        if self.head is None:
            print("List is empty")
            return
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print("None")
    def insert_begin(self,data):  
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    def insert_end(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new_node
    def insert_position(self,data,position):
        if position == 0:
            self.insert_begin(data)
            return
        new_node=Node(data)
        temp=self.head
        for _ in range(position-1):
            if temp is None:
                print("Invalid Position")
                return
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
            return
        if self.head.next is None:
            self.head=None
            return
        temp=self.head
        while temp.next.next:
            temp=temp.next
        temp.next=None 
    def linear_search(self,key):
        temp=self.head
        while temp:
            if temp.data==key:
                return "Element found"
            temp=temp.next
        return "Element not found"
    
sll=SinglyLinkedList()

sll.insert_begin(90)
sll.insert_begin(17)
sll.insert_begin(3)
sll.insert_begin(15)

sll.traverse()

'''sll.insert_end(40)
sll.insert_end(50)
sll.insert_end(60)

sll.traverse()'''