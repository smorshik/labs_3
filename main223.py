while True:
    n = int(input("Введіть ціле число: "))
    
    if n < 10:
        continue  
    elif n > 100:
        break     
    else:
        print(n)  
