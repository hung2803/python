soBoTest = int(input())
for _ in range(soBoTest):
    case = input()
    cases = case.split(" ")
    N = float(cases[0])
    X = float(cases[1])
    M = float(cases[2])
    soNam = 1
    while True:
        L = (N * X) / 100
        if((L + N) < M):
            N = L + N
            soNam += 1
        else:
            break

    print(soNam)