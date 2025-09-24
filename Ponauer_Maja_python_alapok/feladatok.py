def faladat():
    vezeteknev:str = input("Kérek egy vezeték nevet!")
    keresztnev:str = input("Kérek egy keresztnevet: ")
    print(vezeteknev, keresztnev)
    nev:str = vezeteknev + " " + keresztnev
    print("nev változó értéke:", nev)

def eletkor_most():
    nev = input("Adj meg egy nevet: ")
    kor = int(input("Adj meg egy életkort: "))
    print(f"{nev} {kor} éves.")

def eletkor_10_ev_mulva():
    nev = input("Adj meg egy nevet: ")
    kor = int(input("Adj meg egy életkort: "))
    kor_10 = kor + 10
    print(f"{nev} {kor_10} éves.")

def szamtani_kozep():
    szam1 = float(input("Adj meg az 1. számot: "))
    szam2 = float(input("Adj meg a 2. számot: "))
    szam3 = float(input("Adj meg a 3. számot: "))
    atlag = (szam1 + szam2 + szam3) / 3
    print("A három szám számtani közepe:", atlag)


def szamjegyek_kulon():
    szam = input("Adj meg egy 2 vagy 3 jegyű számot: ")
    if len(szam) == 2:  
        print(szam[0], szam[1])
    elif len(szam) == 3:  
        print(szam[0], szam[1], szam[2])
    else:
        print("Hiba: nem 2 vagy 3 jegyű szám.")