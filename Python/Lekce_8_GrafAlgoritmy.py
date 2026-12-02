import heapq # djikstra
from collections import deque # bfs

trate = {
    "Praha": {"Pardubice": 150, "Tábor": 120},
    "Pardubice": {"Praha": 150, "Olomouc": 200, "Brno": 180},
    "Tábor": {"Praha": 120, "Brno": 250},
    "Brno": {"Pardubice": 180, "Tábor": 250, "Olomouc": 100},
    "Olomouc": {"Pardubice": 200, "Brno": 100},
    "Karlovy Vary": {}
}

def najdi_levnou_cestu(graf, start, cil, vyloucene_stanice: set[str]):
    fronta = [(0, start)]
    vzdalenost = {uzel: float("inf") for uzel in graf}
    vzdalenost[start] = 0
    predchudci: dict[str, str | None] = {start: None}

    while fronta:
        aktualnice_cena, uzel = heapq.heappop(fronta)

        if start in vyloucene_stanice or cil in vyloucene_stanice:
            return None
    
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
            if soused in vyloucene_stanice:
                continue
            nova_cena = aktualnice_cena + cena_hrany
            if nova_cena < vzdalenost.get(soused, float("inf")):
                vzdalenost[soused] = nova_cena
                predchudci[soused] = uzel
                heapq.heappush(fronta, (nova_cena, soused))

    return None

print(najdi_levnou_cestu(trate, "Praha", "Olomouc", {"Brno"}))

def bfs_pocet_kroku(graf: dict[str, list[str]], start: str, cil: str) -> int:
    fronta = deque([[start]])
    navstiveno = {start}

    while fronta:
        cesta = fronta.popleft()
        aktualni = cesta[-1]

        if aktualni == cil:
            return len(cesta) -1

        for soused in graf.get(aktualni, []):
            if soused not in navstiveno:
                navstiveno.add(soused)
                fronta.append(cesta + [soused])

    return -1

print(bfs_pocet_kroku(trate, "Praha", "Karlovy Vary"))