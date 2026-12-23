#!/usr/bin/env python3
"""Sematkan semua aset sebagai data URI ke src/index.html.

Hasil: RUNI-Link-preview.html (bisa dibuka di browser) dan
app/src/main/assets/index.html (dipakai APK).
Jalankan tools/extract_tiles.py dulu bila assets/themes2 belum ada.
Musik latar opsional: taruh file di assets/music.mp3 bila ingin ada musik;
tanpa file itu game tetap jalan dengan efek suara saja.
"""
import base64
import json
import os

THEMES = ["hewan", "buah", "sayur", "huruf", "transport", "serangga", "hewanair",
          "pakaian", "rambu", "makanan", "minuman", "dapur", "tukang", "bunga",
          "emoji", "profesi", "olahraga", "mahjong", "bendera", "musik",
          "sekolah", "elektronik", "mainan", "alam"]


def uri(path, mime="image/webp"):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()


def main():
    html = open("src/index.html").read()
    themes = {name: [uri(f"assets/themes2/{name}/tile-{i:02d}.webp") for i in range(48)]
              for name in THEMES}
    runi = {n: uri(f"assets/runi/{n}.webp")
            for n in ["wave", "guide", "celebrate", "think", "surprise", "key"]}
    music = uri("assets/music.mp3", "audio/mpeg") if os.path.exists("assets/music.mp3") \
        else "data:audio/mpeg;base64,"
    html = (html.replace("__BG__", uri("assets/bg.webp"))
                .replace("__THEMES__", json.dumps(themes))
                .replace("__TILES__", json.dumps(themes["hewan"]))
                .replace("__RUNI__", json.dumps(runi))
                .replace("__MUSIC__", music))
    open("RUNI-Link-preview.html", "w").write(html)
    os.makedirs("app/src/main/assets", exist_ok=True)
    open("app/src/main/assets/index.html", "w").write(html)
    print("html KB", len(html) // 1024)


if __name__ == "__main__":
    main()
