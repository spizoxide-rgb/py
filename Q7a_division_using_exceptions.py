def DivExp(a, b):
    assert a > 0, "a must be positive"

    if b == 0:
        raise ZeroDivisionError("Division by zero")

    return a / b


a = int(input("Enter a: "))
b = int(input("Enter b: "))

try:
    print("Result:", DivExp(a, b))
except Exception as e:
    print("Error:", e)
