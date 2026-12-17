class Complex:
    def __init__(self, r, i):
        self.real = r
        self.imag = i


def add(c1, c2):
    return Complex(c1.real + c2.real,
                   c1.imag + c2.imag)


n = int(input("Enter N: "))

result = Complex(0, 0)

for i in range(n):
    r = int(input("Enter real part: "))
    im = int(input("Enter imaginary part: "))

    c = Complex(r, im)
    result = add(result, c)

print("Sum =", result.real, "+", result.imag, "i")
