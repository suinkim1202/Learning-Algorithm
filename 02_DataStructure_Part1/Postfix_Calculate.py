# postfix 기본 수식 계산 방법(C->Python)
# 왼쪽에서 오른쪽으로 scan
# operand -> stack에 push
# operator 
# stack에서 필요한 개수의 operand를 pop
# 연산 수행
# 수행 결과를 다시 stack에 push


def eval(exp):
    op1, op2, value, i = 0
    stack=[] 

    for i in range(len(exp)):
        ch = exp[i]
        if ch != '+' and ch != '-' and ch != '*' and ch != '/': #입력이 피연산자라면
            value = int(ch)
            stack.append(value) # 스택에 추가

        else: # 입력이 연산자라면
            op2 = stack.pop()   # 피연산자를 스택에서 제거한다.
            op1 = stack.pop()

            # pop한 숫자들을 계산하고 스택에 저장한다.
            if ch == "+":
                stack.append(op1+op2)
                break
            
            elif ch == "-":
                stack.append(op1-op2)
                break

            elif ch == "*":
                stack.append(op1*op2)
                break

            elif ch == "/":
                stack.append(op1/op2)
                break
    return stack.pop() # 반환
