# class Node:
#     def __init__(self,data):
#         self.data= data
#         self.next = None

# class Stack:
#     def __init__(self):
#         self.top = None

#     def push(self,new_node):
#         new_node.next = self.top
#         self.top = new_node

#     def pop(self):
#         if self.top is None:
#             print("empty")
#             return

#         print("deleted",self.top.data)

#         self.top = self.top.next

#     def peek(self):
#         if self.top is None:
#             print("stack is empty")
#         else:
#             print(self.top.data)

#     def dis(self):
#         if self.top is None:
#             print("stack is empty")
#             return
        
#         temp = self.top
#         while temp is not None:
#             print(temp.data)
#             temp = temp.next

# s = Stack()

# s.push(Node(5))
# s.push(Node(6))
# s.push(Node(9))

# s.peek()
# s.pop()
# s.dis()



class Myer(Exception):
    "Invalid in"

age = 6
try:
    if age<18:
        raise Myer("lodi")
except Myer as e:
    print(e)