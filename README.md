# DataAnalyzer2

Jednoduchá desktopová aplikácia v jazyku Python na generovanie a analýzu číselných hodnôt. Používa Tkinter na grafické rozhranie a Matplotlib na vykresľovanie grafu.

## Funkcie

- Vygeneruje 50 náhodných celých čísel v rozsahu 1 až 50.
- Pre každú hodnotu vypočíta vzorec `f(x) = x² + 2x + 5`.
- Zobrazí počet, priemer, minimum a maximum pôvodných hodnôt.
- Zobrazí pôvodné aj vypočítané hodnoty v tabuľke.
- Vykreslí obe dátové série v jednom grafe s odlišnými farbami, legendou a samostatnými osami Y.
- Umožňuje vytvoriť novú množinu údajov a zoradiť pôvodné hodnoty.
- Obsahuje kalkulačku na výpočet vzorca pre zadané číslo.

## Požiadavky

- Python 3.10 alebo novší
- Tkinter (zvyčajne je súčasťou štandardnej inštalácie Pythonu; na niektorých Linux distribúciách sa inštaluje samostatne)
- Závislosti uvedené v `requirements.txt`

## Spustenie zo zdrojového kódu

1. Naklonujte repozitár alebo si stiahnite jeho zdrojové súbory.
2. V termináli prejdite do priečinka projektu.
3. Nainštalujte závislosti:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Spustite aplikáciu:

   ```bash
   python main.py
   ```

## Vytvorenie súboru EXE (Windows)

Po nainštalovaní Pythonu a závislostí vytvorte samostatný okenný súbor príkazom:

```bash
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name DataAnalyzer2 main.py
```

Výsledný súbor bude v priečinku `dist/DataAnalyzer2.exe`. Priečinky `build/` a `dist/` obsahujú výstupy zostavenia a nie sú potrebné na spustenie aplikácie zo zdrojového kódu.
