import time
import functools
from typing import Callable, Any
from pathlib import Path
import csv
from collections import deque

class NedostupnaMistnostError(Exception):
    pass


def zmer_cas(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        vysledek = func(*args, **kwargs)
        konec = time.perf_counter()

        trvani = konec - start
        print(f"Funkce {func.__name__} trvala {trvani:.4f} s")

        return vysledek
    return wrapper

class Budova:
    def __init__(self):
        self.mapa: dict[str, list[str]] = {}

    def nacti_z_csv(self, cesta: str | Path) -> None:
        with open(cesta, mode="r", encoding="utf-8", newline="") as f:
            ctecka = csv.DictReader(f, delimiter=";") 

            for radek in ctecka:
                m1 = radek["mistnost_1"]
                m2 = radek["mistnost_2"]

                if m1 not in self.mapa:
                    self.mapa[m1] = []
                if m2 not in self.mapa:
                    self.mapa[m2] = []

                self.mapa[m1].append(m2)
                self.mapa[m2].append(m1)

    @zmer_cas
    def najdi_nejkratsi_cestu(self, start: str, cil: str) -> list[str]:
        if start not in self.mapa or cil not in self.mapa:
            raise NedostupnaMistnostError(f"Místnost {start} nebo {cil} v budově neexistuje.")

        fronta = deque([[start]])
        navstiveno = {start}

        while fronta:
            cesta = fronta.popleft()
            aktualni = cesta[-1]

            if aktualni == cil:
                return cesta

            for soused in self.mapa.get(aktualni, []):
                if soused not in navstiveno:
                    navstiveno.add(soused)
                    fronta.append(cesta + [soused])
            
        raise NedostupnaMistnostError(f"Z {start} do {cil} nevede žádná cesta.")

def vypis_kroky_trasy(trasa: list[str]):
    for i in range(len(trasa) - 1): # -1 proto aby to neuteklo mimo seznam
        yield(f"Krok {i + 1}: Přejdi z {trasa[i]} do {trasa[i + 1]}")

if __name__ == "__main__":
    cesta = Path(__file__).parent / "chodby.csv"
    skola = Budova()
    skola.nacti_z_csv(cesta)
    try:
        trasa = skola.najdi_nejkratsi_cestu("Vchod", "Laborator")
        print(trasa)
        for krok in vypis_kroky_trasy(trasa):
            print(krok)
    except NedostupnaMistnostError as e:
        print("Error: ", e)

    try:
        trasa = skola.najdi_nejkratsi_cestu("Vchod", "Strecha")
        print(trasa)
        for krok in vypis_kroky_trasy(trasa):
            print(krok)
    except NedostupnaMistnostError as e:
        print("Error: ", e)
