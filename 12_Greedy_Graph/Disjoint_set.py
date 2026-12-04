class DisjointSet:
    def __init__(self, size):
        self.parent = [i for i in range(size+1)] #1부터 시작
    
    def find(self, x):
        while x != self.parent[x]:  
            x = self.parent[x]      
        return x
# find 잘 이해되게 정리, find는 root 찾기
# ppt에서 나오는 tree로 예시
# 6이면 parent[6] = 5
# 6이랑 5는 같지 않음. -> x = 5로 바꾸기.
# 5면 parent[5] = 1, 5랑 1이랑 같지 않음. x=1로 바꾸기
# 1이면 parent[1] = 1, 같으니까 return 1


    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            self.parent[rootY] = rootX
            
# 사용 예시
ds = DisjointSet(7) # 8(size+1)개의 원소를 가진 Disjoint Set 생성
print(ds.parent) #0번은 index 맞춤용??, 실제 집합원소: 1~7
ds.union(1, 2) # 원소 1과 2를 같은 집합에 합치기
print(ds.find(2)) # 원소 2의 대표(루트) 찾기