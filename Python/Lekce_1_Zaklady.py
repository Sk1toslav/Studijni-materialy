def analyzuj_cisla(cisla: list[int]) -> tuple[int, int]:
    soucet_sudych: int = 0
    pocet_kladnych = 0

    for cislo in cisla:
        if cislo % 2 == 0:
            soucet_sudych += cislo
        if cislo > 0:
            pocet_kladnych += 1

    return soucet_sudych, pocet_kladnych        

cisla = [1, 5, 2, 9, -5, -7, 1, -2] # Vypisuje to 0 sudých protože -2 od toho odečítá, protože to je taky sudé číslo

print(analyzuj_cisla(cisla))