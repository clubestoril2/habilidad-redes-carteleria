#!/usr/bin/env python3
"""Superpone el escudo oficial del Club Deportivo Estoril II sobre un cartel.

La IA generativa deforma el escudo si lo dibuja ella, así que el cartel se
genera SIN escudo (con una esquina despejada) y el escudo real se pega después.

Según la luminosidad del fondo en la zona del escudo se añade un realce:
  - fondo oscuro -> brillo claro (para que no se pierdan el aro negro ni el
    contorno negro del escudo)
  - fondo claro  -> sombra oscura (para que no se pierda el aro amarillo)

Uso:
  python3 poner_escudo.py cartel.png cartel-final.png
  python3 poner_escudo.py cartel.png final.png --esquina sup-der --ancho 0.20
  python3 poner_escudo.py cartel.png final.png --margen-v 0.14   # cartel 1:1 multired

Requiere Pillow (pip install pillow).
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter, ImageStat

ESCUDO = Path(__file__).resolve().parent.parent / "assets" / "escudo-estoril2-6000.png"
ESQUINAS = ("sup-izq", "sup-der", "inf-izq", "inf-der")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("entrada", help="cartel generado, sin escudo")
    p.add_argument("salida", help="fichero de salida (.png o .jpg)")
    p.add_argument("--esquina", choices=ESQUINAS, default="sup-izq")
    p.add_argument("--ancho", type=float, default=0.18,
                   help="ancho del escudo como fracción del ancho del cartel (0.18)")
    p.add_argument("--margen", type=float, default=0.04,
                   help="margen al borde como fracción del ancho del cartel (0.04)")
    p.add_argument("--margen-v", type=float, default=None,
                   help="margen vertical como fracción del ALTO del cartel "
                        "(por defecto, igual que el margen horizontal)")
    p.add_argument("--realce", choices=("auto", "brillo", "sombra", "no"), default="auto")
    p.add_argument("--escudo", default=str(ESCUDO), help="PNG del escudo con transparencia")
    a = p.parse_args()

    cartel = Image.open(a.entrada).convert("RGBA")
    escudo = Image.open(a.escudo).convert("RGBA")
    escudo = escudo.crop(escudo.getbbox())  # quita el borde transparente

    w = max(1, round(cartel.width * a.ancho))
    h = round(escudo.height * w / escudo.width)
    escudo = escudo.resize((w, h), Image.LANCZOS)

    m = round(cartel.width * a.margen)
    x = m if a.esquina.endswith("izq") else cartel.width - w - m
    mv = m if a.margen_v is None else round(cartel.height * a.margen_v)
    y = mv if a.esquina.startswith("sup") else cartel.height - h - mv

    realce = a.realce
    if realce == "auto":
        zona = cartel.crop((x, y, x + w, y + h)).convert("L")
        realce = "brillo" if ImageStat.Stat(zona).mean[0] < 140 else "sombra"

    if realce != "no":
        r = max(2, w // 40)  # grosor del halo proporcional al escudo
        pad = r * 4
        alfa = Image.new("L", (w + 2 * pad, h + 2 * pad), 0)
        alfa.paste(escudo.getchannel("A"), (pad, pad))
        halo = alfa.filter(ImageFilter.MaxFilter(2 * (r // 2) + 1))
        halo = halo.filter(ImageFilter.GaussianBlur(r))
        if realce == "brillo":
            color, fuerza = (255, 255, 255), 2.2
        else:
            color, fuerza = (0, 0, 0), 0.8
        halo = halo.point(lambda v: min(255, int(v * fuerza)))
        capa = Image.new("RGBA", halo.size, color + (0,))
        capa.putalpha(halo)
        cartel.alpha_composite(capa, (x - pad, y - pad))

    cartel.alpha_composite(escudo, (x, y))

    if a.salida.lower().endswith((".jpg", ".jpeg")):
        cartel.convert("RGB").save(a.salida, quality=92)
    else:
        cartel.save(a.salida)
    print(f"{a.salida}: escudo en {a.esquina}, {w}x{h}px, realce={realce}")


if __name__ == "__main__":
    main()
