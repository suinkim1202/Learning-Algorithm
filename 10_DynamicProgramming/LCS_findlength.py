def LCS(X, Y):
    m = len(X)
    n = len(Y)

    #2차원 배열 만들기, n+1의 열을 만들고, m+1의 행 만들기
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
    return dp[m][n]

print(LCS("baseball", "basketball")) #""붙여야 문자열이 됨.
