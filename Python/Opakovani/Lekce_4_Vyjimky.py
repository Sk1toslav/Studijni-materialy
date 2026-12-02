class NeplatnyVekError(Exception):
    pass

def registruj_uzivatele(jmeno: str, vek: int) -> str:
    if not jmeno.strip():
        raise ValueError("Jméno nesmí být prázdné.")
    if vek < 18 or vek > 120:
        raise NeplatnyVekError("Věk musí být v rozmezí 18 až 120 let.")
    else:
     return f"Uživatel {jmeno.strip()} ({vek} let) byl zaregistrován"

try:
    jmeno = "Pjotr"
    vek1 = 15
    vysledek = registruj_uzivatele(jmeno, vek1)  # Tady může nastat chyba
    print(vysledek)                              # Provede se jen když chyba nenastala
except NeplatnyVekError as e:
    print(f"Chyba registrace: {e}")
except ValueError as e:
    print(f"Chybný vstup: {e}")