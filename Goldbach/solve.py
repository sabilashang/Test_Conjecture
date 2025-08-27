import math

n = 20
count = 0 

def check(num):
    k = math.sqrt(num)
    k = math.floor(k)
    is_prime = True
    
    for i in range(2, k + 1):
        if num % i == 0:
            is_prime = False
            break
    
    if is_prime and num > 1:
        print(f"{num} is prime")
    else:
        print(f"{num} is not prime")

while n % 2 != 0:
    check(n, count)
    n += 2
