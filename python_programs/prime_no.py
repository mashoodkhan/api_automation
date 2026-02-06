def is_prime(n):
    global count
    if n < 2:
        return False
    for i in range(2,n):
        print("range value ",i)
        if n % i == 0:
            return False
    return True

if is_prime(7):
    print("prime")
else:
    print("not prime")