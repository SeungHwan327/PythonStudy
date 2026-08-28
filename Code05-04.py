## 클래스와 함수 선언 부분 ##
class Node() :
    def __init__ (self) :
        self.data = None
        self.link = None

def printNodes(start) :
    current = start
    if current.link == None :
        return
    print(current.data, end=' ')
    while current.link != start :
        current = current.link
        print(current.data, end=' ')
    print()

## 전역 변수 선언 부분 ##
memory=[]
head, current, pre = None, None, None
dataArray = ["풀업","바벨로우","원암덤벨로우","시티드로우","랫풀다운"]

## 메인 코드 부분 ##
if __name__ == "__main__":

    node = Node()
    node.data = dataArray[0]
    head = node
    node.link = head
    memory.append(node)

    for data in dataArray[1:] :
        pre = node
        node = Node()
        node.data = data
        pre.link = node
        node.link = head
        memory.append(node)

    printNodes(head)

    
