class Calculator:
    def evaluate_postfix(self, expression):
        stack = []
        tokens = expression.split()

        for token in tokens:
            if self.is_operand(token):
                stack.append(float(token))

            else: #pop해서 계산한다음 추가
                b = stack.pop()
                a = stack.pop()

                if token == "+":
                    stack.append(a + b) 
                elif token == "-":
                    stack.append(a - b)
                elif token == "*":
                    stack.append(a * b)
                elif token == "/":
                    stack.append(a / b)
                elif token == "^":
                    stack.append(a ** b)

        return stack.pop()

    def tokenization(self, expression):
        token = []
        num = ""

        #어려워요
        for char in expression:
            if char.isdigit() or char == ".":
                num += char

            else:
                if num:
                    token.append(num)
                    num = ""

                if char in "+-*/^()":
                    token.append(char)
        if num:
            token.append(num)

        return token

    #소수점은 어려워요
    def is_operand(self, token):
        try:
            float(token)
            return True
        except ValueError:
            return False

    #우선순위
    def precedence(self, op):   
        if op in ("+", "-"):
            return 1
        elif op in ("*", "/"):
            return 2
        elif op == "^":
            return 3
        return 0


    def infix_to_postfix(self, expression):
        self.stack = []
        self.output = []

        expression = self.tokenization(expression)

        for token in expression:
            if self.is_operand(token):
                self.output.append(token)   # 숫자는 바로 output

            elif token == "(":              # 여는 괄호는 바로 stack
                self.stack.append(token)

            elif token == ")":
                while self.stack and self.stack[-1] != "(": # 여는 괄호 나오기 전까지 
                    self.output.append(self.stack.pop())    # stack에서 pop한다음 output추가
                self.stack.pop()   
                

            else: #연산자일때
                #스택이 비어있지않고
                #맨위가 여는 괄호가 아니고
                #스택 맨 위 연산자의 우선순위가 더 높으면 pop
                #우선순위가 같으면, 현재 연산자가 ^가 아닐 때만 pop

                while (self.stack 
                        and self.stack[-1] != "("
                        and (self.precedence(self.stack[-1]) > self.precedence(token)
                        or (self.precedence(self.stack[-1]) == self.precedence(token)
                        and token!="^"))):
                    self.output.append(self.stack.pop())
                self.stack.append(token)

        while self.stack:
            self.output.append(self.stack.pop())

        return " ".join(self.output)
        


if __name__ == "__main__":
    expression = "3.5+5*(2^3-40.11)^(2+1*2.0)-8.5"
    c = Calculator()
    postfix = c.infix_to_postfix(expression)
    print("후위 표기식:", postfix)

    result = c.evaluate_postfix(postfix)
    print("계산 결과:", result) 


