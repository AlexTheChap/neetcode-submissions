class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numstack = []
        for e in tokens:
            match e:
                case "+":
                    numstack.append(numstack.pop() + numstack.pop())
                case "-":
                    x = numstack.pop()
                    y = numstack.pop()
                    numstack.append(y - x)
                case "*":
                    numstack.append(numstack.pop() * numstack.pop())
                case "/":
                    x = numstack.pop()
                    y = numstack.pop()
                    numstack.append(int(y / x))
                case _:
                    numstack.append(int(e))

        return numstack.pop()
