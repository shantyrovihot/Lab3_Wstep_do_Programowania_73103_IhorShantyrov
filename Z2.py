#z2
liczba = 2
znalezione = 0

while True:

    for i in range(2, liczba):
        if liczba % i == 0:
            break
    else:
        print(liczba, end="," if znalezione < 9 else "")
        znalezione += 1
        if znalezione == 10:
            break
    liczba += 1