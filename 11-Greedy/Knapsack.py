def Knapsack(n, W, wi, bi):
    
    #2차원 배열 만들기
    B = []
    for i in range(n+1):
        row = []
        for w in range(W+1):
            row.append(0)
        B.append(row)

    # i=0일때 w = 0칸은 0으로 채우기
    for w in range(W+1):
        B[0][w] = 0
    # w=0일때 i = 0칸은 0으로 채우기
    for i in range(1, n+1):
        B[i][0] = 0

    # DP 계산
    for i in range(1, n+1):
        for w in range(W+1):
            # 물건 무게가 현재 배냥용량보다 작다면
            if wi[i] <= w:
                #최대이익 비교
                if bi[i] + B[i-1][w-wi[i]] > B[i-1][w]:
                    B[i][w] = bi[i] + B[i-1][w-wi[i]]

                else:
                    B[i][w] = B[i-1][w]
            # 물건 무게가 현재 배낭용량보다 크다면 못 넣는다.
            else:
                B[i][w] = B[i-1][w]

    return B

n = 3
W = 5

# ppt 예시
wi = [0, 2, 3, 4]
bi = [0, 3, 4, 5]

B = Knapsack(n, W, wi, bi)

# DP 테이블 출력
for i in range(n+1):
    print(B[i])

# 최종 최대 이익 출력
print("Maximum Benefit:", B[n][W])
