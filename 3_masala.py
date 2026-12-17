gap=input("Gap kiriting: ")
sozlar=gap.split()

print("So'zlar soni: ", len(sozlar))

if sozlar:
    print("Eng uzun so'z: ", max(sozlar, key=len))
    print("Teskari tartibdagi gap: ", " ".join(sozlar[::-1]))
