def is_prime(num):
    is_prime = True
    if num > 1:
        for divisor in range(2, num):
            if num % divisor == 0:
                is_prime = False
                break
        return is_prime
    else:
        return False
print(is_prime(15))



  

