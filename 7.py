def is_prime(num):
    if num < 2:  
        return False
    for i in range(2, num): 
        if num % i == 0:
            return False
    return True

def generate(li):
    p = []
    np = []
    for n in li:
        if is_prime(n):
            p.append(n)
        else:
            np.append(n)
    return p, np

l = [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

prime, non_prime = generate(l)

print("Original List:", l)
print("Prime Numbers:", prime)
print("Non-Prime Numbers:", non_prime)