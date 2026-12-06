import numpy as np # 행렬 계산
def matrix_Multiply(A, B):
    res = np.matmul(np.array(A), np.array(B))
    return res.tolist()

#제일 간단한 피보나치 수열(Divide and conquer), but 중복계산이 많고 시간복잡도가 2^n이다.
def Fibonacci(n):
    if n == 0: return 0
    if n == 1 or n == 2: return 1
    return Fibonacci(n-1) + Fibonacci(n-2)

# 피보나치 수열 DP버전, O(n), iterative버전
def Fib2(n):
    if n<=1:
        return n
    FT = [0] * (n+1) #칸 만들기
    FT[1] = 1
    for i in range(2, n+1):
        FT[i] = FT[i-1] + FT[i-2]   

    return FT[n]

# 피보나치 수열 DP버전, O(n), recursive버전, 표에 저장하는느낌
def Fib3(n, memo):
    if n<=1:
        return n
    if(memo[n] != -1):  # 전에 피보나치 계산한 값이 있을 때
        return memo[n]  # 계산한 값 활용

    memo[n] = Fib3(n-1, memo) + Fib3(n-2, memo)
    return memo[n]

memo = [0,1]+[-1]*100

# 피보나치 수열 O(log2n), 행렬을 이용한다. #하지만 개인적으로 어려움
def matrix_Power(A, n):
    if n == 1:
        return A
    
    A = matrix_Power(A, n//2)
    A = matrix_Multiply(A, A) #짝수라면 그냥 제곱함.

    if n % 2 :  # 홀수라면 행렬 1번 더 곱하기.
        B = [[1, 1], [1, 0]]
        A = matrix_Multiply(A, B)
    return A

def Fib4(n):
    if n == 0: return 0
    if n == 1 or n == 2 : return 1
    X = [[1, 1], [1, 0]]
    Y = matrix_Power(X,n-1) # 행렬을 n-1번 제곱한다.
    return Y[0][0]

n = 4

print("Recursive:", Fibonacci(n))
print("Iterative DP:", Fib2(n))
print("Memoization:", Fib3(n, memo))
print("Matrix fib:", Fib4(n))