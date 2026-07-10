"""fatiador pra grids BRANCO-NO-PRETO (o inverso do ../video-animado).

uso: python slice_bw.py grid.png saida.png COLS ROWS [THR=30] [INSET=0]

- corta o grid em COLS x ROWS celulas iguais
- pixels mais ESCUROS que THR (fundo preto) viram transparentes
- salva uma TIRA horizontal (frames lado a lado), registro fixo
- se a figura "escorregar" entre celulas, re-registrar por bbox
  (ver slice_grid.py / slice_levanta.py no ../video-animado)
"""
import sys
from PIL import Image

def main():
    grid, out = sys.argv[1], sys.argv[2]
    cols, rows = int(sys.argv[3]), int(sys.argv[4])
    thr = int(sys.argv[5]) if len(sys.argv) > 5 else 30
    inset = int(sys.argv[6]) if len(sys.argv) > 6 else 0

    im = Image.open(grid).convert('RGBA')
    cw, ch = im.width // cols, im.height // rows
    fw, fh = cw - 2 * inset, ch - 2 * inset
    strip = Image.new('RGBA', (fw * cols * rows, fh), (0, 0, 0, 0))

    n = 0
    for r in range(rows):
        for c in range(cols):
            cell = im.crop((c * cw + inset, r * ch + inset,
                            c * cw + inset + fw, r * ch + inset + fh))
            px = cell.load()
            for yy in range(fh):
                for xx in range(fw):
                    rr, gg, bb, aa = px[xx, yy]
                    if max(rr, gg, bb) < thr:
                        px[xx, yy] = (0, 0, 0, 0)
            strip.paste(cell, (n * fw, 0))
            n += 1

    strip.save(out)
    print(f'ok: {n} frames de {fw}x{fh} -> {out}')

main()
