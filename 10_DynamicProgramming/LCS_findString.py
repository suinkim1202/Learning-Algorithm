def LCS(X, Y):
    m = len(X)
    n = len(Y)

    dp = [[None]*(n+1) for i in range(m+1)]

    for i in range(m+1):
        for j in range(n+1):
            #표 기준 행&열 0으로 초기화
            if i == 0 or j == 0:
                dp[i][j] = 0

            #마지막 두 문자가 같을 때, 마지막 글자 빼고 비교
            elif X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1

            #마지막 두 문자가 다를 때, 왼쪽 위쪽 숫자 비교 -> 더 큰 숫자를 고른다.
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp



def findLCS(X, Y, dp):
    m = len(X)
    n = len(Y)
    index = dp[m][n]

# lcs 칸 만들기. 
    lcs = [""] * (index+1)
    lcs[index] = ""
    # 표기준 오른쪽 아래에서 시작
    i = m
    j = n

    while i > 0 and j > 0: 
        #두 현재 글자가 같고, 주변보다 크다면 대각선 이동
        if X[i-1] == Y[j-1]:
            lcs[index-1] = X[i-1]
            i-=1
            j-=1
            index-=1
        # 두 현재 문자가 다르고 위쪽 값이 크면 위쪽으로 이동
        elif dp[i-1][j] > dp[i][j-1]:
            i-=1
        # 두 현재 문자가 다르고 왼쪽 값이 크면 왼쪽으로 이동
        else:
            j-=1
    # 나중에 합치기
    return ''.join(lcs)

X = "baseball"
Y = "basketball"
dp = LCS(X, Y)
print("LCS String:", findLCS(X, Y, dp))
print("LCS Length:", dp[len(X)][len(Y)])