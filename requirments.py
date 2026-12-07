```markdown
# Konfigurowalny Mikołaj w Pythonie (Matplotlib)

Prosty projekt graficzny generujący postać Świętego Mikołaja na tle padającego śniegu przy użyciu biblioteki `matplotlib`. Projekt został zoptymalizowany pod kątem łatwej personalizacji kolorów (kolor skóry, czapki, stroju oraz rękawiczek).

## Wymagania systemowe i programowe (Requirements)

Aby uruchomić ten projekt lokalnie lub w chmurze, potrzebujesz:

1. **Python** w wersji **3.7** lub nowszej.
2. **Biblioteki wymienione poniżej** (można je zainstalować za pomocą managera pakietów `pip`).

### Wymagane biblioteki (Dependencies)

* **matplotlib** (do renderowania grafiki wektorowej i kształtów)
* **numpy** (do obliczeń matematycznych i generowania losowych płatków śniegu)

Możesz zainstalować wszystkie wymagania za pomocą jednej komendy:

```bash
pip install matplotlib numpy
```

## Jak uruchomić projekt?

1. Sklonuj to repozytorium:
   ```bash
   git clone https://github.com/TWOJA_NAZWA_UZYTKOWNIKA/NAZWA_REPOZYTORIUM.git
   ```
2. Przejdź do folderu z projektem:
   ```bash
   cd NAZWA_REPOZYTORIUM
   ```
3. Uruchom skrypt przy użyciu Pythona lub zaimportuj go do swojego środowiska Jupyter Notebook / Google Colab.

## Personalizacja

Na początku głównego skryptu znajdziesz sekcję konfiguracyjną, która pozwala dostosować wygląd postaci:

```python
KOLOR_SKORY = '#ffcc99'      # Paleta kolorów skóry (HEX)
KOLOR_CZAPKI = '#d32f2f'     # Kolor czapki
KOLOR_STROJU = '#d32f2f'     # Kolor płaszcza i spodni
KOLOR_REKAWIC = '#2e7d32'    # Kolor rękawiczek
```
```
