# __init__ (konstruktor): Spustí se automaticky při vytvoření objektu. Nastavuje počáteční atributy.
# self: Odkaz na konkrétní instanci (objekt), se kterou zrovna pracuješ. Musí být prvním parametrem každé metody.
# __str__: Určuje, co se vypíše, když objekt předáš funkci print().

class Trasa:
    def __init__(self, start: str):
        self.start = start
        self.zastavky: list[tuple[str, int]] = []

    def pridej_usek(self, mesto: str, km: int) -> None:
        if km <= 0:
            raise ValueError("Vzdálenost úseku musí být kladná!")
        if not mesto:
            raise ValueError("Město musí mít název!")
        else:
            self.zastavky.append((mesto, km))
    @property
    def celkova_vzdalenost(self) -> int:
        soucet = 0
        for mesto, km in self.zastavky:
            soucet += km
        return soucet

    def __str__(self) -> str:
        return f"Trasa z {self.start} ({len(self.zastavky)} úseků, celkem {self.celkova_vzdalenost} km)"


# Testovácí blok od bota
if __name__ == "__main__":
    # 1. Vytvoření objektu a přidání úseků
    moje_trasa = Trasa("Praha")
    moje_trasa.pridej_usek("Jihlava", 130)
    moje_trasa.pridej_usek("Brno", 85)

    # 2. Kontrola výpočtu a výpisu (__str__ a celkova_vzdalenost)
    print(moje_trasa)  # Vypíše: Trasa z Praha (2 úseků, celkem 215 km)
    print("Celkem km:", moje_trasa.celkova_vzdalenost)  # Vypíše: 215

    # 3. Kontrola, že vyhazuje chybu při záporných km
    try:
        moje_trasa.pridej_usek("Ostrava", -50)
    except ValueError as e:
        print("Chyba úspěšně zachycena:", e)