"""Gera os PNG a partir de icone.svg, usando o Edge sem janela. Uso: python gerar_icones.py"""
import os, subprocess, tempfile
from pathlib import Path
from PIL import Image

PASTA = Path(__file__).resolve().parent
EDGE = next(p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe") if os.path.exists(p))

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
    html, png = Path(t, "i.html"), Path(t, "i.png")
    html.write_text('<body style="margin:0"><img style="display:block;width:1024px" src="%s">' % (PASTA / "icone.svg").as_uri(), encoding="utf8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--user-data-dir=" + str(Path(t, "perfil")), "--window-size=1024,1200", "--screenshot=" + str(png), html.as_uri()],
                   check=True, capture_output=True, timeout=60)
    img = Image.open(png).convert("RGB").crop((0, 0, 1024, 1024))
    for nome, lado in (("icone-512", 512), ("icone-192", 192), ("apple-touch-icon", 180)):
        img.resize((lado, lado), Image.LANCZOS).save(PASTA / (nome + ".png"))
