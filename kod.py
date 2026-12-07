%%writefile app_fixed.py
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# --- KONFIGURACJA STRONY STREAMLIT ---
st.set_page_config(page_title="Interaktywny Mikołaj", layout="centered")
st.title("Interaktywny Święty Mikołaj ❄️")
st.write("Dostosuj kolory Mikołaja za pomocą panelu bocznego i zobacz zmiany na żywo!")

# --- PANEL BOCZNY (SIDEBAR) Z WYBOREM KOLORÓW ---
st.sidebar.header("Ustawienia Wyglądu")
KOLOR_SKORY = st.sidebar.color_picker("Kolor skóry", "#ffcc99")
KOLOR_CZAPKI = st.sidebar.color_picker("Kolor czapki", "#d32f2f")
KOLOR_STROJU = st.sidebar.color_picker("Kolor stroju", "#d32f2f")
KOLOR_REKAWIC = st.sidebar.color_picker("Kolor rękawic", "#2e7d32")

platki_sniegu = st.sidebar.slider("Liczba płatków śniegu", min_value=50, max_value=300, value=150, step=10)

# --- GENEROWANIE WYKRESU ---
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_facecolor('#0d0d26')  # Ciemna noc jako tło

# Padający śnieg
np.random.seed(42)
x_snow = np.random.uniform(-10, 10, platki_sniegu)
y_snow = np.random.uniform(-10, 10, platki_sniegu)
sizes = np.random.uniform(10, 50, platki_sniegu)
ax.scatter(x_snow, y_snow, color='white', s=sizes, alpha=0.8, edgecolors='none', zorder=1)

# Worek z prezentami
worek_glowny = plt.Circle((-3.5, -4.5), 2.2, color='#8d6e63', zorder=2)
ax.add_patch(worek_glowny)
worek_gora = plt.Polygon([[-4.0, -2.5], [-3.0, -2.5], [-2.5, -1.5], [-4.5, -1.5]], color='#a1887f', zorder=2)
ax.add_patch(worek_gora)
sznur = plt.Rectangle((-3.9, -2.6), 1.0, 0.2, color='#fbc02d', zorder=2.1)
ax.add_patch(sznur)

# Nogi i buty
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

# Tułów
tulow = plt.Circle((0, -5), 4, color=KOLOR_STROJU, zorder=3)
ax.add_patch(tulow)

# Pas
pas = plt.Rectangle((-3.6, -5.5), 7.2, 0.9, color='black', zorder=4)
ax.add_patch(pas)
klamra = plt.Rectangle((-0.9, -5.7), 1.8, 1.3, edgecolor='#fbc02d', facecolor='none', linewidth=3, zorder=5)
ax.add_patch(klamra)

pas_pionowy = plt.Rectangle((-0.4, -4.6), 0.8, 3.2, color='white', zorder=4)
ax.add_patch(pas_pionowy)

# Ręce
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

# Głowa
glowa = plt.Circle((0, -0.5), 2.2, color=KOLOR_SKORY, zorder=3)
ax.add_patch(glowa)

# Broda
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

# Czapka
for x in np.linspace(-2.2, 2.2, 7):
    futerko = plt.Circle((x, 1.4), 0.45, color='white', zorder=5)
    ax.add_patch(futerko)

czapka_x = [-2.2, 2.2, 1.5, -0.5]
czapka_y = [1.5, 1.5, 4.5, 3.5]
czapka = plt.Polygon(np.column_stack((czapka_x, czapka_y)), color=KOLOR_CZAPKI, zorder=4)
ax.add_patch(czapka)

pompon = plt.Circle((1.6, 4.6), 0.6, color='white', zorder=5)
ax.add_patch(pompon)

ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_aspect('equal')
plt.axis('off')

# --- WYŚWIETLENIE WYKRESU W STREAMLIT ---
st.pyplot(fig)
