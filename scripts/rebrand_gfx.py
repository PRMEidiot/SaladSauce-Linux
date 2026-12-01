#!/usr/bin/env python3
"""Replace the title and logo of the BIOS boot menu (gfxboot) with SaladSauce.

For each <dir>/{gfx,gfx1,top}-cpio: extract, edit back800.jpg, repack
(cpio -H bin, same file order as the original).
"""
import math
import os
import shutil
import subprocess
import sys
import tempfile
from PIL import Image, ImageDraw, ImageFont

BOOT = os.path.expanduser("~/saladsauce/work/iso/boot")
FONT = "/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf"
TITLE = "SaladSauce Linux 1.0"
BIOS_LINE = "released 1 December 2026  (bios boot)"
TEXT_COLOR = (200, 200, 200)


def draw_logo(img):
    """Erase the antiX logo and draw a green circle + the SaladSauce text."""
    d = ImageDraw.Draw(img)
    d.rectangle([10, 70, 215, 290], fill=(0, 0, 0))

    # green circle with glow, drawn at 4x to smooth the edges
    s, size = 4, 220
    big = Image.new("RGB", (size * s, size * s), (0, 0, 0))
    px = big.load()
    cx = cy = size * s / 2
    for y in range(size * s):
        for x in range(size * s):
            r = math.hypot(x - cx, y - cy) / s  # radius in real pixels
            if r <= 62:  # body of the "lettuce leaf"
                t = r / 62
                px[x, y] = (int(40 + 60 * (1 - t)), int(150 + 70 * (1 - t)), int(50 + 30 * (1 - t)))
            elif r <= 100:  # soft glow around it
                g = (1 - (r - 62) / 38) ** 2
                px[x, y] = (int(10 * g), int(70 * g), int(25 * g))
    disc = big.resize((size, size), Image.LANCZOS)
    img.paste(disc, (108 - size // 2, 165 - size // 2))

    # leaf veins
    d = ImageDraw.Draw(img)
    d.line([(108, 215), (108, 120)], fill=(210, 245, 190), width=3)
    for dy in (150, 172, 194):
        d.line([(108, dy), (84, dy - 22)], fill=(210, 245, 190), width=2)
        d.line([(108, dy), (132, dy - 22)], fill=(210, 245, 190), width=2)

    # logo text, centered at x=108
    f = ImageFont.truetype(FONT, 25)
    w = d.textlength("SaladSauce", font=f)
    d.text((108 - w / 2, 262), "SaladSauce", font=f, fill=(255, 255, 255))


def edit_jpg(path, name):
    img = Image.open(path).convert("RGB")
    draw_logo(img)
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FONT, 18)
    d.rectangle([245, 106, 620, 130], fill=(0, 0, 0))  # line 1 (title)
    d.text((250, 110), TITLE, font=f, fill=TEXT_COLOR)
    if name == "top":  # line 2 holds antiX's release date
        d.rectangle([245, 138, 620, 160], fill=(0, 0, 0))
        d.text((250, 141), BIOS_LINE, font=ImageFont.truetype(FONT, 16), fill=(170, 170, 170))
    img.save(path, "JPEG", quality=92)


def repack(cpio_path, name):
    tmp = tempfile.mkdtemp(prefix="gfx_")
    try:
        with open(cpio_path, "rb") as fh:
            subprocess.run(["cpio", "-idm", "--quiet"], cwd=tmp, stdin=fh, check=True)
        with open(cpio_path, "rb") as fh:
            order = subprocess.run(["cpio", "-t", "--quiet"], stdin=fh, check=True,
                                   capture_output=True, text=True).stdout
        edit_jpg(os.path.join(tmp, "back800.jpg"), name)
        out = subprocess.run(["cpio", "-o", "-H", "bin", "--quiet"], cwd=tmp, input=order.encode(),
                             check=True, capture_output=True).stdout
        with open(cpio_path, "wb") as fh:
            fh.write(out)
        print(f"ok  {cpio_path}  ({len(out)} bytes)")
    finally:
        shutil.rmtree(tmp)


def main():
    for sub in ("isolinux", "syslinux"):
        for name in ("gfx", "gfx1", "top"):
            repack(os.path.join(BOOT, sub, f"{name}-cpio"), name)


if __name__ == "__main__":
    sys.exit(main())
