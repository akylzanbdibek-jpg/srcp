n = int(input("Введите n: "))

found = False

for x in range(1, int(n**0.5) + 1):
    for y in range(1, int(n**0.5) + 1):
        for z in range(1, int(n**0.5) + 1):
            if x * x + y * y + z * z == n:
                print("Да")
                print(x, y, z)
                found = True
                break
        if found:
            break
    if found:
        break

if not found:
    print("Нет")
