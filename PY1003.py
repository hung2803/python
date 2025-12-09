phepToans = input()
if(len(phepToans) == 9):
    phepToan = phepToans.split(" ")
    if((int(phepToan[0]) + int(phepToan[2])) == int(phepToan[4])):
        print("YES")
    else:
        print("NO")