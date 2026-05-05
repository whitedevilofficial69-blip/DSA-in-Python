class Node:
    def __init__(self, a, b=None):
        self.a = a
        self.b = b

class singlylinkedlist:
    def __init__(self,a = None):
        self.a=a
        
    def insertatbeg(self,value):
        temp = Node(value)
        temp.b = self.a
        self.a = temp
        
    def insertinmid(self,value,loc):
        temp = Node(value)
        t1 = self.a
        while(t1 is not None):
            if(t1.a == loc):
                temp.b = t1.b
                t1.b = temp
                break
            t1 = t1.b
        
    def insertatend(self,value):
        temp = Node(value)
        if(self.a != None):
            t1 = self.a
            while(t1.b != None):
                t1 = t1.b
            t1.b = temp
        else:
            self.a = temp
            
    def printsll(self):
        t1 = self.a
        while t1 is not None:
            print(t1.a)
            t1 = t1.b
        
        
        
obj = singlylinkedlist()

obj.insertatbeg(10)
obj.insertatbeg(20)
obj.insertatbeg(30)
obj.insertinmid(50,20)
obj.insertatend(100)
obj.printsll()
            
            
            
            
            
            
    





