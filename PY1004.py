import math

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def euler_totient(n):
    if n == 1:
        return 1
    
    count = 0
    for i in range(1, n):
        if gcd(i, n) == 1:
            count += 1
    return count

def is_prime(k):
    if k <= 1:
        return False
    if k <= 3:
        return True
    
    if k % 2 == 0 or k % 3 == 0:
        return False
    
    i = 5
    while i * i <= k:
        if k % i == 0 or k % (i + 2) == 0:
            return False
        i += 6
    
    return True

def solve():
    try:
        t = int(input())
    except EOFError:
        return 

    for _ in range(t):
        try:
            n = int(input())
        except EOFError:
            break
        except ValueError:
            continue
            
        K = euler_totient(n)
        
        result = is_prime(K)
        
        print("YES" if result else "NO")

solve()