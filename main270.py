print('цей код буде перевіряти на автоморфне число')
n = int(input('введіть число: '))
square = n * n

temp = n
count = 0
while temp > 0:
    count += 1
    temp //= 10

if square % (10 ** count) == n:
    print('true')
else:
    print('false')