class Time:
    def __init__(self, h, m, s):
        self.hours = h
        self.minutes = m
        self.seconds = s

    def total(self):
        return self.hours * 3600 + self.minutes * 60 + self.seconds


h = int(input("Enter hours: "))
m = int(input("Enter minutes: "))
s = int(input("Enter seconds: "))

t = Time(h, m, s)

print("Total seconds:", t.total())
