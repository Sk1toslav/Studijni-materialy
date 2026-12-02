import csv
from pathlib import Path
import time
import functools
from typing import Callable, Any
import heapq

class NeplatnaTrasaError(Exception):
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

def nacti_graf_z_csv(cesta: str | Path) -> dict[str, dict[str, int]]:
    graf: dict[str, dict[str, int]] = {}
    with open(cesta, mode="r", encoding="utf-8", newline="") as f:
        ctecka = csv.DictReader(f, delimiter=";") 
        for radek in ctecka:
            odkud = radek["odkud"]
            kam = radek["kam"]
            cas = int(radek["cas"])

            if odkud not in graf:
                graf[odkud] = {}
            if kam not in graf:
                graf[kam] = {}

            graf[odkud][kam] = cas
            
        return graf

@zmer_cas
def najdi_levnou_cestu(graf, start, cil):
    if start not in graf or cil not in graf:
        raise NeplatnaTrasaError(f"Neznámá stanice: {start} nebo {cil}!")

    fronta = [(0, start)]
    vzdalenost = {uzel: float("inf") for uzel in graf}
    vzdalenost[start] = 0
    predchudci: dict[str, str | None] = {start: None}

    while fronta:
        aktualnice_cena, uzel = heapq.heappop(fronta)

    
        if aktualnice_cena > vzdalenost[uzel]:
            continue

        if uzel == cil:
            cesta = []
            krok: str | None = cil
            while krok is not None:
                cesta.append(krok)
                krok = predchudci[krok]
            return int(aktualnice_cena), cesta[::-1]

        for soused, cena_hrany in graf.get(uzel, {}).items():
            nova_cena = aktualnice_cena + cena_hrany
            if nova_cena < vzdalenost.get(soused, float("inf")):
                vzdalenost[soused] = nova_cena
                predchudci[soused] = uzel
                heapq.heappush(fronta, (nova_cena, soused))

    return None

if __name__ == "__main__":
    try:
        cesta = Path(__file__).parent / "spoje.csv"
        graf = nacti_graf_z_csv(cesta)
        print(najdi_levnou_cestu(graf, "A", "D"))
    except NeplatnaTrasaError as e:
        print("Zachycena chyba: ", e)

    try:
        print(najdi_levnou_cestu(graf, "A", "Z"))
    except NeplatnaTrasaError as e:
            print("Zachycena chyba: ", e)