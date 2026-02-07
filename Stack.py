def postfixeval(expr):
    stack=[]
    for item in expr:
        print("\nItem:",item)
        if item not in "+-*/":
            stack.append(float(item))
            print("Push->",stack)
        else:
            b=stack.pop()
            a=stack.pop()
            
            if item == "+":
                stack.append(a+b)
               
            elif item == "-":
                stack.appedn(a-b)
            elif item=="*":
                stack.append(a*b)
            elif item=="/":
                stack.append(a/b)
            
    return stack.pop()
expr = ["3", "4", "+", "2", "*", "7", "/"]

answer = postfixeval(expr)

print("\nReturned Answer:", answer)                            