n=int(input("Nechta son kiritasiz: "))
sonlar=[]

for i in range(n):
    son=int(input("Son kiriting: "))
    sonlar.append(son)

print("Teskari tartib: ", sonlar[::-1])
print("O'sish tartibida: ", sorted(sonlar))
print("Kamayish tartibida: ", sorted(sonlar, reverse=True))