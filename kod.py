import matplotlib.pyplot as plt
import numpy as np

# =========================================================================
# KONFIGURACJA KOLORÓW (Możesz tu łatwo zmienić wygląd Mikołaja!)
# =========================================================================
KOLOR_SKORY = '#ffcc99'      # np. '#ffcc99', '#8d5524', '#e0ac69', '#f1c27d'
KOLOR_CZAPKI = '#d32f2f'     # np. '#d32f2f' (czerwony), '#4a148c' (fioletowy)
KOLOR_STROJU = '#d32f2f'     # np. '#d32f2f' (czerwony), '#1b5e20' (zielony)
KOLOR_REKAWIC = '#2e7d32'    # np. '#2e7d32' (zielony), '#37474f' (ciemnoszary)
# =========================================================================

# Ustawienie rozmiaru wykresu
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_facecolor('#0d0d26')  # Ciemna noc jako tło

# --- PADAJĄCY ŚNIEG ---
np.random.seed(42)
num_snowflakes = 150
x_snow = np.random.uniform(-10, 10, num_snowflakes)
y_snow = np.random.uniform(-10, 10, num_snowflakes)
sizes = np.random.uniform(10, 50, num_snowflakes)
ax.scatter(x_snow, y_snow, color='white', s=sizes, alpha=0.8, edgecolors='none', zorder=1)

# --- WOREK Z PREZENTAMI (zorder=2) ---
worek_glowny = plt.Circle((-3.5, -4.5), 2.2, color='#8d6e63', zorder=2)
ax.add_patch(worek_glowny)
worek_gora = plt.Polygon([[-4.0, -2.5], [-3.0, -2.5], [-2.5, -1.5], [-4.5, -1.5]], color='#a1887f', zorder=2)
ax.add_patch(worek_gora)
sznur = plt.Rectangle((-3.9, -2.6), 1.0, 0.2, color='#fbc02d', zorder=2.1)
ax.add_patch(sznur)

# --- MIKOŁAJ (zorder >= 2.5) ---

# 1. NOGI I BUTY
lewa_noga = plt.Rectangle((-1.8, -8), 1, 3, color=KOLOR_STROJU, zorder=2.5)
ax.add_patch(lewa_noga)
prawa_noga = plt.Rectangle((0.8, -8), 1, 3, color=KOLOR_STROJU, zorder=2.5)
ax.add_patch(prawa_noga)

lewy_but = plt.Rectangle((-2.2, -8.8), 1.4, 0.9, color='black', zorder=3)
ax.add_patch(lewy_but)
lewy_nosek = plt.Circle((-2.2, -8.35), 0.45, color='black', zorder=3)
ax.add_patch(lewy_nosek)

prawy_but = plt.Rectangle((0.8, -8.8), 1.4, 0.9, color='black', zorder=3)
ax.add_patch(prawy_but)
prawy_nosek = plt.Circle((2.2, -8.35), 0.45, color='black', zorder=3)
ax.add_patch(prawy_nosek)

ax.add_patch(plt.Rectangle((-2.2, -9.0), 1.4, 0.2, color='#333333', zorder=3))
ax.add_patch(plt.Rectangle((0.8, -9.0), 1.4, 0.2, color='#333333', zorder=3))

# 2. TUŁÓW
tulow = plt.Circle((0, -5), 4, color=KOLOR_STROJU, zorder=3)
ax.add_patch(tulow)

# Pas i klamra
pas = plt.Rectangle((-3.6, -5.5), 7.2, 0.9, color='black', zorder=4)
ax.add_patch(pas)
klamra = plt.Rectangle((-0.9, -5.7), 1.8, 1.3, edgecolor='#fbc02d', facecolor='none', linewidth=3, zorder=5)
ax.add_patch(klamra)

pas_pionowy = plt.Rectangle((-0.4, -4.6), 0.8, 3.2, color='white', zorder=4)
ax.add_patch(pas_pionowy)

# 3. RĘCE I RĘKAWICE
lewa_reka = plt.Polygon([[-3.2, -4.5], [-5.0, -3.5], [-4.7, -2.8], [-2.8, -3.8]], color=KOLOR_STROJU, zorder=4)
ax.add_patch(lewa_reka)
lewy_mankiet = plt.Circle((-4.85, -3.15), 0.4, color='white', zorder=5)
ax.add_patch(lewy_mankiet)
lewa_rekawica = plt.Circle((-5.2, -2.9), 0.4, color=KOLOR_REKAWIC, zorder=5)
ax.add_patch(lewa_rekawica)

prawa_reka = plt.Polygon([[3.2, -4.5], [5.0, -2.5], [4.5, -2.0], [2.8, -3.8]], color=KOLOR_STROJU, zorder=4)
ax.add_patch(prawa_reka)
prawy_mankiet = plt.Circle((4.75, -2.25), 0.4, color='white', zorder=5)
ax.add_patch(prawy_mankiet)
prawy_rekawica = plt.Circle((5.1, -1.9), 0.4, color=KOLOR_REKAWIC, zorder=5)
ax.add_patch(prawy_rekawica)

# 4. GŁOWA (Twarz)
glowa = plt.Circle((0, -0.5), 2.2, color=KOLOR_SKORY, zorder=3)
ax.add_patch(glowa)

# Broda i wąsy
beard_positions = [
    (-1.5, -1.5), (-1, -2), (0, -2.5), (1, -2), (1.5, -1.5),
    (-0.5, -1.8), (0.5, -1.8), (-1, -1), (1, -1), (0, -1.2)
]
for pos in beard_positions:
    broda_part = plt.Circle(pos, 0.8, color='#f5f5f5', zorder=4)
    ax.add_patch(broda_part)

# Oczy i nos
oko_l = plt.Circle((-0.7, 0.2), 0.2, color='black', zorder=5)
oko_p = plt.Circle((0.7, 0.2), 0.2, color='black', zorder=5)
os_nos = plt.Circle((0, -0.2), 0.35, color='#e57373', zorder=5)
ax.add_patch(oko_l)
ax.add_patch(oko_p)
ax.add_patch(os_nos)

policzek_l = plt.Circle((-1.3, -0.1), 0.3, color='#ff8a80', alpha=0.5, zorder=4)
policzek_p = plt.Circle((1.3, -0.1), 0.3, color='#ff8a80', alpha=0.5, zorder=4)
ax.add_patch(policzek_l)
ax.add_patch(policzek_p)

# 5. CZERWONA CZAPKA
for x in np.linspace(-2.2, 2.2, 7):
    futerko = plt.Circle((x, 1.4), 0.45, color='white', zorder=5)
    ax.add_patch(futerko)

czapka_x = [-2.2, 2.2, 1.5, -0.5]
czapka_y = [1.5, 1.5, 4.5, 3.5]
czapka = plt.Polygon(np.column_stack((czapka_x, czapka_y)), color=KOLOR_CZAPKI, zorder=4)
ax.add_patch(czapka)

pompon = plt.Circle((1.6, 4.6), 0.6, color='white', zorder=5)
ax.add_patch(pompon)

# Ustawienia osi i widoku
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')
plt.axis('off')

plt.title("Customizable Santa Claus ❄️", color='white', fontsize=16, fontweight='bold', pad=-20)
plt.show()
