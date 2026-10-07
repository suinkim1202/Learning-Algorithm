"""
Doubly Linked List Implementation

    - head node가 없는 경우 

"""


class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None                # 첫 번째 노드
        self.tail = None                # 마지막 노드, 리스트가 비어 있으면 둘다 None이다.


    # 리스트의 맨 앞에 삽입
    def insert_first(self, data):             # 예시
        new_node = Node(data)           # [5]
        new_node.next = self.head       # 첫번째 node랑 잇기 [5]->[10](head)

        # head에 node가 있다면 
        if self.head is not None:       # [10]<->[20]<-tail, head를 10이라고 생각.
            self.head.prev = new_node   # [5]<->[10](head)

        # 빈 리스트인 경우
        else:
            self.tail = new_node        # 없으면 tail도 new node 가리키기

        self.head = new_node            # head가 새노드[5]를 가리키기 [5](head)<->[10]
        

    # 리스트의 맨 뒤에 삽입
    def insert_last(self, data):
        new_node = Node(data)

        # 빈 리스트인 경우
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        # 기존 리스트의 맨 뒤에 삽입
        new_node.prev = self.tail       # [4](tail)<-[5]
        self.tail.next = new_node       # [4](tail)<->[5]
        self.tail = new_node            # [4]<->[5](tail)


    # target 값을 가진 (첫 번째) 노드를 찾아 그 노드의 바로 뒤에 새로운 노드를 삽입한다.
    def insert_after(self, target_data, data): # target 값을 가진 노드 앞 뒤 확인 필요
        new_node = Node(data)   # [20]<->[30]에서 [20]뒤에 [25]넣기
        current = self.head

        while current is not None:
            if current.data == target_data: #20
                new_node.next = current.next    #[25]->[30]
                new_node.prev = current         #[20]<-[25]->[30]

                if current.next is not None:
                    current.next.prev = new_node    #[20]<-[25]<->[30]
                         #[20]<->[25]<->[30]
                else:
                    self.tail = new_node

                current.next = new_node
                return
            
            current = current.next

    # 리스트의 맨 앞 노드 삭제
    def delete_first(self): #[5](head)<->[10]
        if self.head is None:
            return

        if self.head.next is None:
            self.head = None
            self.tail = None

        else:
            self.head = self.head.next  #head 옮기기
            self.head.prev = None
        
    # 리스트의 맨 뒤 노드 삭제
    def delete_last(self):
        if self.tail is None:
            return

        if self.tail.prev is None:
            self.head = None
            self.tail = None

        else:
            self.tail = self.tail.prev     #tail 옮기기
            self.tail.next = None          

    # data를 가진 노드 삭제
    def delete(self, data):
        current = self.head

        # 삭제할 노드 탐색
        while current is not None:
            if current.data == data:
                break
            current = current.next

        # 삭제할 노드가 없는 경우
        if current is None:
            return

        # 이전 노드와 연결
        if current.prev is not None:
            current.prev.next = current.next
        else:
            # 첫 번째 노드를 삭제하는 경우
            self.head = current.next

        # 다음 노드와 연결
        if current.next is not None:
            current.next.prev = current.prev
        else:
            # 마지막 노드를 삭제하는 경우
            self.tail = current.prev


    # data 값을 가진 노드 검색
    # 찾으면 해당 노드를 반환, 없으면 None 반환
    def search(self, data):
        current = self.head

        while current is not None:
                if current.data == data:
                    return current

                current = current.next
                    
                
        # 삭제할 노드가 없는 경우
        return None
                

    # head부터 tail까지 순서대로 출력
    def print_forward(self): 
        current = self.head

        while current is not None:
            print(current.data, end = " ")
            current = current.next

        print()

    # tail부터 head까지 순서대로 출력
    def print_backward(self):
        current = self.tail

        while current is not None:
            print(current.data, end = " ")
            current = current.prev

        print()
    

if __name__ == '__main__':

    # --------------------------------
    # Test
    # --------------------------------

    L = DoublyLinkedList()

    # 삽입 테스트
    L.insert_first(20)
    L.insert_first(10)
    L.insert_last(30)
    L.insert_last(40)

    print("\nForward: ")
    L.print_forward()
    # 예상 결과: 10 20 30 40

    print("\nBackward:")
    L.print_backward()
    # 예상 결과: 40 30 20 10


    # 중간 삽입 테스트
    L.insert_after(20, 25)

    print("\nAfter insert:")
    L.print_forward()
    # 예상 결과: 10 20 25 30 40


    # 삭제 테스트
    L.delete_first()
    L.delete_last()
    L.delete(25)

    print("\nAfter delete:")
    L.print_forward()
    # 예상 결과: 20 30


    # 탐색 테스트
    node = L.search(30)

    if node is not None:
        print("\nFound:", node.data)
    else:
        print("\nNot found")

    # 예상 결과: Found: 30
