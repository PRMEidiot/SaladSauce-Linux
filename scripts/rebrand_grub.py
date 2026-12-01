#!/usr/bin/env python3
"""Rebrand the UEFI (GRUB) boot menu and make sysVinit the default init.

- Replaces the antiX logo in the GRUB theme backgrounds with the SaladSauce logo
  (reuses draw_logo() from rebrand_gfx.py).
- Puts SysVinit first in the `inits` list of grub/config/init.cfg; GRUB picks the
  first entry as the default init.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw  # noqa: E402
from rebrand_gfx import draw_logo  # noqa: E402

BOOT = os.path.expanduser("~/saladsauce/work/iso/boot")
THEME = os.path.join(BOOT, "grub", "theme")


def logo_layer():
    """Return the 205x220 logo cut-out, drawn on the 800x600 canvas."""
    canvas = Image.new("RGB", (800, 600), (0, 0, 0))
    draw_logo(canvas)
    return canvas.crop((10, 70, 215, 290))


def patch_800():
    path = os.path.join(THEME, "gfx_background.jpg")
    img = Image.open(path).convert("RGB")
    draw_logo(img)
    img.save(path, "JPEG", quality=92)


def patch_1024():
    path = os.path.join(THEME, "background.jpg")
    img = Image.open(path).convert("RGB")
    d = ImageDraw.Draw(img)
    d.rectangle([12, 85, 285, 375], fill=(0, 0, 0))  # keeps the star at y~387
    layer = logo_layer()
    scale = 1.28  # 800x600 -> 1024x768
    layer = layer.resize((round(layer.width * scale), round(layer.height * scale)), Image.LANCZOS)
    img.paste(layer, (round(10 * scale), round(70 * scale)))
    img.save(path, "JPEG", quality=92)


def patch_init_order():
    path = os.path.join(BOOT, "grub", "config", "init.cfg")
    lines = open(path).read().split("\n")
    sysv = next(i for i, l in enumerate(lines) if 'inits="$inits SysVinit' in l)
    runit = next(i for i, l in enumerate(lines) if 'inits="$inits Runit' in l)
    if sysv > runit:  # not swapped yet
        lines[sysv], lines[runit] = lines[runit], lines[sysv]
        open(path, "w").write("\n".join(lines))
        print("init.cfg: SysVinit is now first (default)")
    else:
        print("init.cfg: already patched")


if __name__ == "__main__":
    patch_800()
    patch_1024()
    patch_init_order()
    print("ok")
