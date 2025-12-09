def tinh(a, b):
    while True:
        c = a % b
        if(c == 0):
            return b
        else:
            a = b
            b = c
            
def is_prime_trial_division(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True
    
soBoTest = int(input())
for _ in range(soBoTest):
    test = input()
    strs = test.split(" ")
    a = abs(int(strs[0]))
    b = abs(int(strs[1]))
    c = a
    if(a < b):
        a = b
        b = c
    ucln = tinh(a, b)
    ucln = str(ucln)
    total = 0
    for i in range(len(ucln)):
        total = total + int(str(ucln)[i])
        i+=1
    if(is_prime_trial_division(total)):
        print("YES")
    else:
        print("NO")