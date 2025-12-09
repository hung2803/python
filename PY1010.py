numberTest = int(input())

for _ in range(numberTest):
    str = input()
    if(str[:2] == str[-2:]):
        print("YES")
    else:
        print("NO")