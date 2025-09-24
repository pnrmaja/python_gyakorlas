def feladat1():
    szam1:float = float(input("Adj meg egy számot: "))
    szam2:float = float(input("Adj meg egy számot: "))
    szam3:float = float(input("Adj meg egy számot: "))
    if szam1 == szam2 or szam1 == szam3 or szam2 == szam3:
        print("Van egyenlő a számok között!")
    else:
        print("Nincs egyenlő a számok között!")
    
def feladat1_1():
    a:float = float(input("Adj meg egy számot: "))
    b:float = float(input("Adj meg egy számot: "))
    if a < b:
        print(a, "<", b)
    elif a > b:
        print(a, ">", b)
    else:
        print(a, "=", b)
    
def feladat2():
    pont = float(input("Adj meg egy pontszámot (0-100): "))
    if pont >= 90:
        print("Jeles")
    elif pont >= 75:
        print("Jó")
    elif pont >= 60:
        print("Közepes")
    elif pont >= 50:
        print("Elégséges")
    else:
        print("Elégtelen")

def feladat3():
    jegy = int(input("Adj meg egy jegyet (1-5): "))
    match jegy:
        case 5:
            print("Jeles")
        case 4:
            print("Jó")
        case 3:
            print("Közepes")
        case 2:
            print("Elégséges")
        case _:
            print("Elégtelen")
    
def feladat4():
    szam = int(input("Adj meg egy egész számot: "))
    if 0 <= szam <= 9:
        print("Előző szám:", szam - 1)
        print("Következő szám:", szam + 1)

def feladat5():
    a = int(input("Adj meg egy számot: "))
    b = int(input("Adj meg egy számot: "))
    if a > b:
        a, b = b, a
    print("Növekvő sorrend:", a, b)

def feladat6():
    nev1 = input("Adj meg egy keresztnevet: ")
    nev2 = input("Adj meg egy keresztnevet: ")
    if nev1 < nev2:
        print(nev1, nev2)
    else:
        print(nev2, nev1)

def feladat7():
    szam1 = float(input("Adj meg egy számot: "))
    szam2 = float(input("Adj meg egy számot: "))
    szam3 = float(input("Adj meg egy számot: "))
    if szam1 > szam2:
        szam1, szam2 = szam2, szam1
    if szam1 > szam3:
        szam1, szam3 = szam3, szam1
    if szam2 > szam3:
        szam2, szam3 = szam3, szam2
    print("Növekvő sorrend:", szam1, szam2, szam3)