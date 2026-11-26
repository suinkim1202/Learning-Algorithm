def Power(base, exp):
    result = 1

    while exp>0:
        if exp%2==1:
            result *= base
        base *= base
        exp //= 2
    return result

print(Power(5,12))
print(Power(5,19))
