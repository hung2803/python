N = int(input())
for so in range(N):
    test = input()
    check = True
    for a in test:
        if(int(a) == 4 or int(a) == 7):
            continue
        else:
            check = False
    if(check):
        print("YES")
    else:
        print("NO")