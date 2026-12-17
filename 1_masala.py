n=int(input("Nechta son kiritasiz: "))
juftlar=[]

for i in range(n):
    son=int(input("Son kiriting: "))
    if son%2==0:
        juftlar.append(son)

print("Juft sonlar: ", juftlar)
print("Juft sonlar soni: ", len(juftlar))

if juftlar:
    print("Juft sonlar o'rtachasi: ", sum(juftlar)/len(juftlar))

        