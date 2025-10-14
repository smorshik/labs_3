n = int(input('введіть кількість чисел: '))
count = 0
for i in range(n):
    x = int(input('введіть число: '))
    if x == 0:
        count += 1
print(count)