a = int(input("введіть перше число: "))
b = int(input("введіть друге число: "))

while b != 0:
    a, b = b, a % b

print(a)
