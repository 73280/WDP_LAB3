gol = int(input("Podaj liczbę goli: "))
bonus = 0
punkty = gol * 10

if gol > 10:
    bonus += 10
elif gol > 5:
    bonus += 5

punkty += bonus
print(punkty)