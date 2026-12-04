
# Graph (인접 리스트, directed)
graph = {
    1: [2, 3],
    2: [4, 5],
    3: [4, 6],
    4: [5, 7],
    5: [7],
    6: [7],
    7: []
}

#방문 여부 저장, 방문 안 했으면 false, 했으면 true
visited = [False] * 8

 
def DFS(vertex):
    visited[vertex] = True
    print(vertex, end=" ") #방문한곳 출력하기

    for next in graph[vertex]:
        if not visited[next]:   #방문 안 했으면 DFS 추가
            DFS(next)


#DFS 시작하기, 1만 해도 DFS함수에서 DFS(next)라는 재귀현상 때문에 모두 출력됨.
DFS(1)
