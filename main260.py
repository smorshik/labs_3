a = int(input('введіть число: '))
b = int(input('введіть степінь: '))
result = 1
for i in range(b):
    result *= a
print(result)