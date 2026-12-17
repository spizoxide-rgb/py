import csv

file = open("data.csv", "r")
data = csv.DictReader(file)
rows = list(data)
file.close()

print("Data:", rows)

column = input("Enter column name: ")

values = []

for row in rows:
    values.append(float(row[column]))

print("Maximum:", max(values))
print("Minimum:", min(values))
print("Average:", sum(values) / len(values))
