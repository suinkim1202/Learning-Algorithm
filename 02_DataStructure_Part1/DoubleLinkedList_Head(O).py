#이중 연결 리스트_헤드 노드가 존재할 때
class DListNode:
    def __init__(self, data = None):
        self.data = data
        self.llink = None               #초기화
        self.rlink = None

class DoubleLinkedList:
    def __init__(self):
        self.head = DListNode()
        self.head.llink = self.head     #head 만들기
        self.head.rlink = self.head

    def insert(self, before, data):     #Ex) A<->C 중간에 10를 삽입하자. before.l/rlink는 A와 C사이에 original link를 의미한다.
        newNode = DListNode(data)
        newNode.llink = before          #A(before)(rlink) <- (llink)10(rlink)
        newNode.rlink = before.rlink    #A(rlink) <- (llink)10(rlink) -> (llink)C
        before.rlink.llink = newNode    #A(rlink) <- (llink)10(rlink) <-> (llink)C
        before.rlink = newNode          #A(rlink) <-> (llink)10(rlink) <-> (llink)C

        return newNode

    def delete(self, removed):
        if removed == self.head:        #removed : 내가 뺄 data
            return

        removed.llink.rlink = removed.rlink
        removed.rlink.llink = removed.llink

    def print_list(self):
        p = self.head.rlink
        while(p!=self.head):
            print(p.data, end = " ")
            p=p.rlink                    #우측으로 이동하기

        print()

if __name__ == '__main__':
        L = DoubleLinkedList()
        n1 = L.insert(L.head, 10)         #10
        n2 = L.insert(n1, 20)             #10 20
        n3 = L.insert(n2, 30)             #10 20 30
        L.print_list()

        L.delete(n2) #10 30
        L.print_list()    




        
