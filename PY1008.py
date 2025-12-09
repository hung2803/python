str = input()
strs = list(str)
countT = 0
countH = 0
for _ in str:
    if(_.islower()):
        countT += 1
    else:
        countH += 1
if(countH > countT):
    print(str.upper())
else:
    print(str.lower())