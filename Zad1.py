x = int(input("Podaj liczbę punktów: "))

if x > 80:
    print("Egzamin zaliczony w terminie 0")
elif x >= 50:
    print("Egzamin zaliczony, możesz jednak poprawić")
else:
    print("Egzamin niezaliczony, musisz go poprawić!")
