print("\nArray\n")
student_list = ['Cenon','Bautista','Miral','Lumanlan','Balon']
print(f"Section: BSIT - SE - 2A: {student_list}")

print("\nLinked List\n")
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None


    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node


    def display(self):
        current = self.head

        if current is None:
            print("The list is empty.")
            return

        while current is not None:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


    def search(self, value):
        current = self.head

        while current is not None:

            if current.data == value:
                return True

            current = current.next

        return False


    def delete(self, value):
        current = self.head

        previous = None

        while current is not None:

            if current.data == value:

                if previous is None:
                    self.head = current.next

                else:
                    previous.next = current.next

                    print(value, "has been deleted.")
                    return

            previous = current
            current = current.next

        print(value, "was not found.")



my_list = LinkedList()
print("Inserting values...")
my_list.insert(10)
my_list.insert(20)
my_list.insert(30)
my_list.insert(40)
print("\nLinked List:")
my_list.display()
print("\nSearch Operation:")
value = 30
if my_list.search(value):
    print(value, "was found.")
else:
    print(value, "was not found.")
value = 50
if my_list.search(value):
    print(value, "was found.")
else:
    print(value, "was not found.")
print("\nDelete Operation:")
my_list.delete(20)
print("\nLinked List after deleting 20:")
my_list.display()
my_list.delete(40)
print("\nLinked List after deleting 40:")
my_list.display()

print("\nStack\n")
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        if self.top == None:
            return True
        else:
            return False

    def push(self, data):
        if self.top == None:
            self.top = Node(data)
        else:
            new_top = Node(data)
            new_top.next = self.top
            self.top = new_top

    def pop(self):
        if self.is_empty():
            return None
        else:
            poppednode = self.top
            self.top = self.top.next
            poppednode.next = None
            return poppednode.data

    def peek(self):
        if self.is_empty():
            return None
        else:
            return self.top.data

    def display(self):
        next_top = self.top
        if self.is_empty():
            print("Stack Underflow")
        else:
            while(next_top != None):
                print(next_top.data, end="")
                next_top = next_top.next
                if(next_top != None):
                    print(" -> ", end="")
            return

list = Stack()

while True:
  print("="*23)
  print("Stack Using Linked List")
  print("="*23)
  print("1. Push\n2. Pop\n3. Peek\n4. Display\n5. Check if Empty\n6. Exit")
  print("="*23)
  choice = input("Select Action: ")
  if choice.isdigit():
    if choice == "1":
      add = input("What do you want to add? ")
      add.strip
      list.push(add)
      list.display()
    if choice == "2":
      print("Removing the most reccent addition")
      list.pop()
      list.display()
    if choice == "3":
      print(f"Latest addition: {list.peek()}")
    if choice == "4":
      list.display()
    if choice == "5":
      if list.is_empty():
        print("Stack is Empty")
        list.display()
      else:
        print("Stack is Filled")
        list.display()
    if choice == "6":
      print("Exting...")
      print("Exited Succsesfully!")
      break
  else:
    print("Not a valid number or out of range")

print("\nExpress Convertion\n")
pass

print("\nRuntime Analysis\n")
