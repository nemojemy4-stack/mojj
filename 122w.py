def is_prime(n):
    if(n > 1):
        i = 2
        while True:
            if (n % i == 0):
                return False
            i += 1
            if(i == n):
                return True
    else:
                return False
print(is_prime(13))
print(is_prime(4))
        
