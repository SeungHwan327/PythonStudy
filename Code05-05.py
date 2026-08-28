## 클래스와 함수 선언 부분 ##
class Node() :
    def __init__ (self) :
        self.data = None
        self.link = None

def printNodes(start) :
    current = start
    if current.link == None :
        return
    print(current.data, end = ' ')
    while current.link != start :
        current = current.link
        print(current.data, end = ' ')
    print()

def insertNode(findData, insertData) :
    global memory, head, current, pre

    if head.data == findData :
        node = Node()
        node.data = insertData
        node.link = head
        last = head
        while last.link != head :
            last = last.link
        last.link = node
        head = node
        return

    current = head
    while current.link != head :
        pre = current
        current = current.link
        if current.data == findData :
            node = Node()
            node.data = insertData
            node.link = current
            pre.link = node
            return

    node = Node()
    node.data = insertData
    current.link = node
    node.link = head

## 전역 변수 선언 부분 ##
memory = []
head, current, pre = None, None, None
dataArray = ["사레레","ohp","숄더프레스","페이스풀","리버스펙덱플라이"]

## 메인 코드 부분 ##
if __name__ == "__main__" :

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

    insertNode("사레레","풀업")
    printNodes(head)
