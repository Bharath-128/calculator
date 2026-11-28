while True:
    first = input("First number (or exit): ")
    if first == "exit":
        print("Goodbye!")
        break

    a = float(first)
    op = input("Operator (+ - * /): ")
    b = float(input("Second number: "))

    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        if b == 0:
            print("Cannot divide by zero")
        else:
            print(a / b)
    else:
        print("Invalid operator")