wejscie = input("Podaj literę: ")
if wejscie.isalpha():
    if wejscie.isupper():
        print("Duża litera")
    else:
        print("Mała litera")
else:
    print("Nie podano litery!!!")