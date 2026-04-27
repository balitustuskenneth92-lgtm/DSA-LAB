class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
        
node1 = Node('Hawakan mo ang aking beat')
head = node1

def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode 
    else:
        newNode.next = head
        head = newNode 
        
def traverseLinkedList():
    current = head
    while(current):
        print(current.data, end= "->")
        current = current.next 
                
        
                
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head = newNode 
    else:
        current = head
        while(current.next != None):
            current = current.next 
        current.next = newNode
        
def insertNodeAfterGivenNode(data, node):
    newNode = Node(data)
    global head
    
    if(head == None):
        head = newNode
    else:
        current = head
        prev = head
        while(prev.data != node):
             prev = current 
             current = current.next 
             if(current == None):
                print('The node does not exist')
                
    
    newNode.next = current
    prev.next = newNode
      
                  
                
insertNodeAtTheBeginning('hinawakan ni ezek') 
insertNodeAtTheBeginning('hinawakan rin ni jepe')
insertNodeAtTheEnd('hinawakan ng lahat')
insertNodeAtTheEnd('hinawakan ni lebron')
insertNodeAfterGivenNode('bading', 'hinawakan ng lahat')  
traverseLinkedList()
        
        
        
        