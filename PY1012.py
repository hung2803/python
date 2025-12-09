soNguyen = input()
soNguyens = soNguyen.split(" ")
a = int(soNguyens[0])
K = int(soNguyens[1])
N = int(soNguyens[2])
b = 0
day_so = " "
total = a + b
while (a + b) <= N:
    if(total > N):
        break
    if(total % K == 0):
        day_so += (str(b) + " ")
    b+=1
if(day_so == ""):
    print(-1)
else:
    print(day_so)