BYREK_CMIMI = 120
LENG_CMIMI = 80
ZBRITJE = 0.10

byrek = int(input("Sasia e byrekëve: "))
leng = int(input("Sasia e lëngjeve: "))
ka_karte = input("Ke kartë studenti? po/jo: ").lower().strip()

nenshum = byrek * BYREK_CMIMI + leng * LENG_CMIMI
zbritje_txt = "0%"
total = nenshum

if ka_karte == "po":
    total = round(nenshum * (1 - ZBRITJE), 2)
    zbritje_txt = "10%"

print("-------------------------")
print(f"Nën-totali: {nenshum} Lek")
print(f"Zbritja: {zbritje_txt}")
print(f"Totali për pagesë: {total} Lek")
