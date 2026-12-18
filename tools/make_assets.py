#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif for ARA 1478 (PIL only)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#fb923c"
NAME = "Cosmic Microwave Background Lab"
N = 1478

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def hexrgb(h):
    return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

def scene(draw, w, h, phase):
    acc = hexrgb(ACCENT)
    if N == 1478:  # mottled sky oval
        draw.ellipse([w*0.06, h*0.30, w*0.62, h*0.88], fill=(67, 20, 7), outline=acc, width=4)
        seed = 1478
        for i in range(90):
            seed = (seed * 1103515245 + 12345) % 2147483648
            x = w*0.10 + (seed % 1000) / 1000 * w*0.48
            seed = (seed * 1103515245 + 12345) % 2147483648
            y = h*0.36 + (seed % 1000) / 1000 * h*0.44
            r = 8 + (i % 5) * 7
            col = acc if i % 3 else (96, 165, 250)
            draw.ellipse([x-r, y-r*0.6, x+r, y+r*0.6], fill=col)
    elif N == 1479:  # chirp waveform stage
        draw.rounded_rectangle([w*0.05, h*0.30, w*0.64, h*0.88], 24, fill=(8, 47, 58), outline=acc, width=3)
        pts = []
        for i in range(240):
            t = i / 239
            f = 4 + 46 * t ** 2.6
            amp = (10 + 120 * (t / 0.86) ** 2.2) if t < 0.86 else 130 * math.exp(-(t - 0.86) * 22)
            pts.append((w*0.07 + t * w*0.55, h*0.59 + amp * 0.32 * math.sin(2 * math.pi * f * t * 0.32 + phase)))
        draw.line(pts, fill=acc, width=5)
    elif N == 1480:  # ice detector strings
        draw.rounded_rectangle([w*0.05, h*0.26, w*0.64, h*0.92], 20, fill=(6, 32, 51), outline=acc, width=3)
        seed = 1480
        for s in range(9):
            x = w * (0.10 + s * 0.062)
            draw.line([x, h*0.28, x, h*0.90], fill=(60, 130, 160), width=2)
            for d in range(11):
                seed = (seed * 1103515245 + 12345) % 2147483648
                y = h * (0.32 + d * 0.052) + (seed % 7)
                r = 6 if (s + d + int(phase)) % 7 else 10
                draw.ellipse([x-r, y-r, x+r, y+r], fill=acc)
    else:  # particle shower cone
        cx, cy = w*0.35, h*0.34
        draw.line([cx, h*0.24, cx, cy], fill=acc, width=5)
        seed = 1481
        for i in range(130):
            seed = (seed * 1103515245 + 12345) % 2147483648
            depth = (seed % 1000) / 1000
            seed = (seed * 1103515245 + 12345) % 2147483648
            off = ((seed % 1000) / 1000 * 2 - 1) * depth * w*0.26
            x, y = cx + off, cy + depth * h*0.52
            col = acc if i % 5 else (103, 232, 249)
            draw.line([cx, cy, x, y], fill=col, width=2)
            draw.ellipse([x-3, y-3, x+3, y+3], fill=(251, 207, 232))
        draw.ellipse([cx-8, cy-8, cx+8, cy+8], fill=acc)

def frame(w, h, phase):
    img = Image.new("RGB", (w, h), (7, 11, 20))
    d = ImageDraw.Draw(img)
    acc = hexrgb(ACCENT)
    d.rounded_rectangle([18, 18, w-18, h-18], 28, outline=(36, 54, 80), width=2)
    d.text((48, 44), f"ARA {N}", font=font(30), fill=acc)
    d.text((48, 88), NAME, font=font(40 if w > 900 else 30), fill=(229, 237, 247))
    scene(d, w, h, phase)
    # stat cards on the right
    labels = ["EN · PT · ES", "127.0.0.1", "local-first"]
    for i, lab in enumerate(labels):
        x0, y0 = w*0.70, h*(0.32 + i*0.20)
        d.rounded_rectangle([x0, y0, w*0.94, y0 + h*0.15], 18, fill=(13, 23, 40), outline=(34, 56, 90), width=2)
        d.text((x0+22, y0+h*0.045), lab, font=font(30 if w > 900 else 22), fill=acc)
    return img

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1200, 675, 0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(800, 450, i * 0.9) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")

if __name__ == "__main__":
    main()
