import csv
from pathlib import Path

def celkova_hodnota_skladu(cesta_k_soubru: str | Path ) -> int:
    celkova_hodnota = 0

    with open(cesta_k_soubru, mode="r", encoding="utf-8", newline="") as f:
        ctecka = csv.DictReader(f, delimiter=";") 
        for radek in ctecka:
            cena = int(radek["cena"])
            kusy = int(radek["kusy"])
            celkova_hodnota += cena * kusy

    return celkova_hodnota

cesta = Path(__file__).parent / "zbozi.csv"

print(celkova_hodnota_skladu(cesta))