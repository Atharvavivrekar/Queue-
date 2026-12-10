class Queue:
    def __init__(self,size):
        self.size = size
        self.queue = [None] * size
        self.front = 0
        self.rear = 0
        self.available = size
    
    def enqueue (self,value):
        if self.available == 0:
            print("Queue overflow")
        else:
            self.queue[self.rear] = value
            self.rear = (self.rear + 1)%self.size
            self.available -= 1
    
    def dequeue(self):
        if self.available == self.size:
            print("Queue underflow")
        else:
            self.queue.pop(self.front)
            self.front = (self.front + 1)%self.size
            self.front += 1
        
    def peek(self):
        print(self.queue[self.front])
    def get_rear(self):
        print(self.queue[self.rear])
    def display(self):
        print(self.queue)


q = Queue(4)
import random 
for i in range(5):
    q.display()
    q.peek()
    q.get_rear()
    q.enqueue(random.randint(1,20))


for i in range(5):
    q.display()
    q.peek()
    q.get_rear()
    q.dequeue()