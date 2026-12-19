"""Gera os ícones do jogo (mão apontando em fundo amarelo). Uso: python gerar_icones.py"""
import os
from PIL import Image, ImageDraw

PASTA = os.path.dirname(os.path.abspath(__file__))
PAREDE, LINHA, TINTA, ROSA, BRANCO = "#ffc21a", "#dba41f", "#1b0714", "#ff2e6e", "#ffffff"
N = 2048  # desenha grande e reduz (bordas suaves)
img = Image.new("RGB", (N, N), PAREDE)
d = ImageDraw.Draw(img)
for y in range(150, N, 290):
    d.rectangle([0, y, N, y + 30], fill=LINHA)

E = 4.6  # escala do desenho (mesmas medidas da mão do jogo, 300 x 170)
DX, DY = (N - 300 * E) / 2, (N - 165 * E) / 2

def bloco(x, y, w, h, r, cor):
    c = [DX + x * E, DY + y * E, DX + (x + w) * E, DY + (y + h) * E]
    m = 4.5 * E
    d.rounded_rectangle([c[0] - m, c[1] - m, c[2] + m, c[3] + m], (r + 4.5) * E, fill=TINTA)
    d.rounded_rectangle([c[0] + m, c[1] + m, c[2] - m, c[3] - m], max(r - 4.5, 1) * E, fill=cor)

bloco(8, 44, 58, 92, 12, ROSA)
bloco(54, 32, 122, 116, 44, BRANCO)
bloco(132, 74, 66, 28, 14, BRANCO)
bloco(132, 98, 62, 28, 14, BRANCO)
bloco(128, 122, 54, 25, 12, BRANCO)
bloco(142, 36, 148, 40, 20, BRANCO)
bloco(88, 8, 76, 33, 16, BRANCO)

for nome, t in (("icone-512", 512), ("icone-192", 192), ("apple-touch-icon", 180)):
    img.resize((t, t), Image.LANCZOS).save(os.path.join(PASTA, nome + ".png"))
