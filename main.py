""""
def alfa (s) :
    s = s .lower
    v = list (s)
    for i in range (0, len (v)) :
        if v[i] == 'ä' :
            v[i] = 'å' :
        elif v[i] == 'å':
            v[i] = 'ä'
    return v

#uppgift 8.9
def fyll(lista, undre_index, ovre_index, varde):
    for i in range(undre_index, ovre_index + 1):
        lista[i] = varde
def main():
    a = [0] * 15
    print("Före:", a)
    fyll(a, 5, 9, 2.3)
    print("Efter:", a)
if __name__ == "__main__":
    main()

#uppgift 8.10
def storsta(sekvens):
    if len(sekvens) == 0:
        return None
    if len(sekvens) == 1:
        return sekvens[0]
    storsta_rest = storsta(sekvens[:-1])
    sista = sekvens[-1]
    if storsta_rest > sista:
        return storsta_rest
    else:
        return sista

lista = [3, 7, 2, 9, 5]
print("Största talet:", storsta(lista))

#uppgift8.11
ord_lista = input("Skriv några ord separerade med mellanslag: ").split()
ny_lista = sorted(ord_lista, key=len)
print("Orden sorterade efter längd:")
print(ny_lista)


#uppgift 8.12
lon = 25000
antal_ar = int(input("Hur många år gäller avtalet? "))
for ar in range(1, antal_ar + 1):
    print("År", ar, "Lön:", round(lon, 2), "kr")
    lon = lon * 1.03 + 900 """