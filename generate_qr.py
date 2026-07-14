"""
Générateur de QR Code haute résolution pour le restaurant.
Bibliothèque requise : pip install qrcode[pil]

Usage :
    python generate_qr.py
"""

import qrcode
from qrcode.constants import ERROR_CORRECT_H

# ── Configuration ──────────────────────────────────────────────────────────────
URL         = "https://seifallahbhj.github.io/Grab-Go/"   # ← Remplacez par votre URL réelle
OUTPUT_FILE = "qrcode_restaurant.png"

# Taille de chaque module (pixel). 20 = ~2000 px pour impression haute résolution
BOX_SIZE    = 20

# Bordure blanche autour du QR (en nombre de modules)
BORDER      = 4
# ───────────────────────────────────────────────────────────────────────────────


def generate_qr(url: str, output: str, box_size: int, border: int) -> None:
    qr = qrcode.QRCode(
        version=None,                   # Calcul automatique de la version
        error_correction=ERROR_CORRECT_H,  # Correction d'erreur maximale (30 %)
        box_size=box_size,
        border=border,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(output)

    width, height = img.size
    print(f"[OK] QR Code genere avec succes !")
    print(f"    Fichier  : {output}")
    print(f"    URL      : {url}")
    print(f"    Resolution : {width} x {height} px")
    print(f"    Correction d'erreur : H (30 %)")


if __name__ == "__main__":
    generate_qr(URL, OUTPUT_FILE, BOX_SIZE, BORDER)
