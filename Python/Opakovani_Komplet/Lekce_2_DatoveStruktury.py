# list (seznam) | [1, 2, 3] | Uspořádaný, měnitelný, povoluje duplicity. Základní pole pro data.
# tuple (entice) | (1, 2) | Uspořádaný, neměnný (immutable). Hodí se pro souřadnice nebo návrat více hodnot z funkce.
# dict (slovník) | {"klic": 10} | Dvojice klíč: hodnota. Okamžité vyhledávání podle klíče. Základ pro reprezentaci grafu (sousedé uzlu).
# set (množina) | {1, 2, 3} | Neuspořádaný, bez duplicit. Extrémně rychlá kontrola x in mnozina (klíčové pro visited v BFS).

def souhrn_utrat(objednavky: list[tuple[str, int]]) -> dict[str, int]:
    souhrn = {}
    for zakaznik, hodnota in objednavky:
        souhrn[zakaznik] = souhrn.get(zakaznik, 0) + hodnota

        # NEBO
        # if zakaznik not in souhrn:
        #   souhrn[zakaznik] = 0
        #   souhrn[zakaznik] += hodnota
    return souhrn    

objednavky = [
    ("Petr", 250),
    ("Jana", 400),
    ("Petr", 150),
    ("Karel", 100),
    ("Jana", 200),
]

print(souhrn_utrat(objednavky))
