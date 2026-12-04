#iterative version O(log2n)
def Power(base, exp):
    result = 1

    while exp>0:
        if exp%2==1:    #홀수면 1번 더 곱해줘야함
            result *= base 
        base *= base
        exp //= 2
    return result

print(Power(5,12)) #((((((5^2)^2)^2)^2)^2)^2)
print(Power(5,19))
