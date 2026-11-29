"""Front page of 29 November 2026: stdlib-only, draws a 1024x1024 PNG."""
import os
import struct
import zlib

W = H = 1024
PAPER = (248, 243, 232)
INK = (24, 24, 24)
RED = (176, 32, 32)
NAVY = (30, 52, 96)
GREY = (110, 108, 100)
WHITE = (255, 255, 255)
TEAL = (18, 110, 105)
ORANGE = (214, 110, 20)

# 5x7 bitmap font: one line per glyph, letter + 35 bits (7 rows x 5).
FONT = (
 'A01110100011000111111100011000110001'
 'B11110100011000111110100011000111110'
 'C01110100011000010000100001000101110'
 'D11110100011000110001100011000111110'
 'E11111100001000011110100001000011111'
 'F11111100001000011110100001000010000'
 'G01110100011000010111100011000101111'
 'H10001100011000111111100011000110001'
 'I01110001000010000100001000010001110'
 'K10001100101010011000101001001010001'
 'L10000100001000010000100001000011111'
 'M10001110111010110101100011000110001'
 'N10001110011010110011100011000110001'
 'O01110100011000110001100011000101110'
 'P11110100011000111110100001000010000'
 'Q01110100011000110001101011001001101'
 'R11110100011000111110101001001010001'
 'S01111100001000001110000010000111110'
 'T11111001000010000100001000010000100'
 'U10001100011000110001100011000101110'
 'V10001100011000110001100010101000100'
 'W10001100011000110101101011101110001'
 'X10001100010101000100010101000110001'
 'Y10001100010101000100001000010000100'
 '001110100011001110101110011000101110'
 '100100011000010000100001000010001110'
 '201110100010000100110010001000011111'
 '311111000100010000010000011000101110'
 '511111100001111000001000011000101110'
 '600110010001000011110100011000101110'
 '711111000010001000100010001000010000'
 '801110100011000101110100011000101110'
 '901110100011000101111000010001001100'
 ' 00000000000000000000000000000000000'
 '.00000000000000000000000000110001100'
 ',00000000000000000000011000010001000'
 '-00000000000000001110000000000000000'
 'J00111000100001000010000101001001100'
 'Z11111000010001000100010001000011111'
)
F = {}
for _i in range(0, len(FONT), 36):
    F[FONT[_i]] = [int(FONT[_i + 1 + _r * 5:_i + 6 + _r * 5], 2)
                   for _r in range(7)]


class Page:
    def __init__(self):
        self.px = bytearray(PAPER) * (W * H)

    def dot(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            i = (yy * W + x) * 3
            self.px[i:i + w * 3] = bytes(c) * w

    def line(self, x0, y0, x1, y1, c):
        n = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(n + 1):
            self.dot(round(x0 + (x1 - x0) * i / n),
                     round(y0 + (y1 - y0) * i / n), c)

    def disc(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.dot(xx, yy, c)

    def text(self, s, x, y, sc=2, c=INK):
        cx = x
        for ch in s.upper():
            g = F.get(ch, F[' '])
            for r in range(7):
                bits = g[r]
                for col in range(5):
                    if bits >> (4 - col) & 1:
                        self.rect(cx + col * sc, y + r * sc, sc, sc, c)
            cx += 6 * sc
        return cx

    def tw(self, s, sc=2):
        return len(s) * 6 * sc - sc

    def centre(self, s, y, sc=2, c=INK):
        self.text(s, (W - self.tw(s, sc)) // 2, y, sc, c)


def wrap(s, n):
    words, lines, cur = s.split(), [], ''
    for w_ in words:
        nxt = (cur + ' ' + w_).strip()
        if len(nxt) <= n:
            cur = nxt
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def save_png(page, path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += page.px[y * W * 3:(y + 1) * W * 3]

    def chunk(t, d):
        return (struct.pack('>I', len(d)) + t + d +
                struct.pack('>I', zlib.crc32(t + d) & 0xFFFFFFFF))

    png = (b'\x89PNG\r\n\x1a\n' +
           chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)) +
           chunk(b'IDAT', zlib.compress(bytes(raw), 9)) + chunk(b'IEND', b''))
    open(path, 'wb').write(png)


def m_ballot(p, x, y):
    p.rect(x + 8, y + 44, 64, 40, NAVY)
    p.rect(x + 8, y + 44, 64, 6, RED)
    p.rect(x + 24, y + 18, 32, 28, WHITE)
    p.line(x + 30, y + 30, x + 36, y + 38, RED)
    p.line(x + 36, y + 38, x + 50, y + 22, RED)
    p.rect(x + 20, y + 62, 40, 2, WHITE)


def m_flag(p, x, y):
    p.rect(x + 8, y + 30, 72, 46, RED)
    p.rect(x + 8, y + 30, 36, 24, NAVY)
    p.disc(x + 26, y + 42, 8, WHITE)
    p.disc(x + 26, y + 42, 4, NAVY)


def m_ship(p, x, y):
    p.line(x + 8, y + 60, x + 80, y + 60, INK)
    p.line(x + 14, y + 60, x + 20, y + 78, INK)
    p.line(x + 74, y + 60, x + 68, y + 78, INK)
    p.line(x + 20, y + 78, x + 68, y + 78, INK)
    p.line(x + 44, y + 60, x + 44, y + 34, INK)
    p.line(x + 38, y + 40, x + 52, y + 48, ORANGE)
    p.line(x + 44, y + 34, x + 56, y + 50, RED)
    p.line(x + 50, y + 30, x + 58, y + 48, ORANGE)
    p.rect(x + 8, y + 88, 72, 2, TEAL)
    p.rect(x + 16, y + 96, 56, 2, TEAL)


def m_cross(p, x, y):
    p.rect(x + 16, y + 28, 56, 56, WHITE)
    p.rect(x + 38, y + 36, 12, 40, RED)
    p.rect(x + 28, y + 46, 32, 12, RED)
    p.rect(x + 16, y + 96, 56, 2, RED)


def m_drone(p, x, y):
    p.rect(x + 36, y + 44, 20, 10, NAVY)
    p.line(x + 36, y + 49, x + 18, y + 34, INK)
    p.line(x + 56, y + 49, x + 74, y + 34, INK)
    p.line(x + 36, y + 49, x + 18, y + 64, INK)
    p.line(x + 56, y + 49, x + 74, y + 64, INK)
    for cx, cy in [(16, 32), (76, 32), (16, 66), (76, 66)]:
        p.disc(x + cx, y + cy, 7, GREY)
    p.rect(x + 10, y + 88, 72, 2, NAVY)
    p.rect(x + 18, y + 96, 56, 2, NAVY)


def m_blast(p, x, y):
    p.line(x + 8, y + 84, x + 34, y + 40, INK)
    p.line(x + 34, y + 40, x + 56, y + 84, INK)
    p.line(x + 44, y + 84, x + 66, y + 52, INK)
    p.line(x + 66, y + 52, x + 84, y + 84, INK)
    for dx, dy in [(0, -26), (18, -18), (26, 0), (18, 18),
                   (0, 26), (-18, 18), (-26, 0), (-18, -18)]:
        p.line(x + 46, y + 30, x + 46 + dx, y + 30 + dy, ORANGE)
    p.disc(x + 46, y + 30, 5, RED)


def m_quake(p, x, y):
    p.rect(x + 10, y + 44, 20, 40, NAVY)
    p.rect(x + 38, y + 30, 24, 54, NAVY)
    p.rect(x + 68, y + 52, 18, 32, NAVY)
    pts = [(8, 96), (20, 96), (28, 78), (36, 104), (44, 84),
           (52, 100), (60, 82), (68, 98), (80, 96)]
    for a, b in zip(pts, pts[1:]):
        p.line(x + a[0], y + a[1], x + b[0], y + b[1], RED)


def cell(p, x, y, tag, col, head, summ, motif):
    p.rect(x, y, 468, 1, INK)
    p.rect(x, y + 177, 468, 1, INK)
    p.rect(x, y, 1, 178, INK)
    p.rect(x + 467, y, 1, 178, INK)
    p.rect(x, y + 1, 468, 5, col)
    p.text(tag, x + 12, y + 14, 2, col)
    yy = y + 40
    for ln in wrap(head, 28)[:2]:
        p.text(ln, x + 12, yy, 2)
        yy += 18
    yy = y + 82
    for ln in wrap(summ, 28)[:3]:
        p.text(ln, x + 12, yy, 2, GREY)
        yy += 16
    motif(p, x + 360, y + 38)


def main():
    p = Page()
    p.rect(16, 16, 992, 2, INK)
    p.rect(16, 1006, 992, 2, INK)
    p.rect(16, 16, 2, 992, INK)
    p.rect(1006, 16, 2, 992, INK)
    p.centre('THE WORLD IN ONE PAGE', 30, 5)
    p.rect(32, 84, 960, 3, INK)
    p.centre('SUNDAY 29 NOVEMBER 2026', 100, 3)
    p.rect(32, 134, 960, 1, INK)
    p.rect(32, 152, 960, 1, INK)
    p.rect(32, 331, 960, 1, INK)
    p.rect(32, 152, 1, 180, INK)
    p.rect(991, 152, 1, 180, INK)
    p.text('SPAIN VOTES', 48, 168, 2, RED)
    p.text('SPAIN VOTES IN SNAP ELECTION', 48, 196, 3)
    p.text('38.7 MILLION VOTERS DECIDE 350 SEATS - PP LEADING', 48, 246, 2)
    p.text('SPAIN VOTES IN A SNAP GENERAL ELECTION', 48, 268, 2, GREY)
    m_ballot(p, 868, 180)
    cells = [
        (32, 348, 'TAIWAN', TEAL, 'KMT WINS LOCAL POLLS',
         'KMT TAKES 11 OF 22 RACES, NUCLEAR VOTE PASSES 62-38', m_flag),
        (524, 348, 'STRAIT OF HORMUZ', RED, 'TANKERS BURN IN THE STRAIT',
         'TWO TANKERS EXPLODE AFTER HITTING MINES NEAR KHASAB; '
         'IRAN SAYS IT DOWNED A DRONE', m_ship),
        (32, 534, 'GAZA', RED, 'STRIKE KILLS TWO MSF WORKERS',
         'FUNERALS IN GAZA CITY; MSF TOLL NOW 17', m_cross),
        (524, 534, 'UKRAINE', NAVY, 'DRONE STRIKES KILL 10',
         'SEVEN DEAD IN NIZHYN, KYIV SANK CORVETTE MERKURY '
         'WITH A SEA DRONE', m_drone),
        (32, 720, 'AFGHANISTAN', ORANGE, 'BLAST KILLS 10 IN KUNAR',
         'DEPOT BLAST IN ASADABAD; 110 WOUNDED, MOSTLY CHILDREN', m_blast),
        (524, 720, 'LOS ANGELES', TEAL, 'QUAKE OFF MANHATTAN BEACH',
         'MAGNITUDE 5.0 FELT ACROSS LA; NO MAJOR DAMAGE', m_quake),
    ]
    for c in cells:
        cell(p, *c)
    p.rect(32, 916, 960, 72, INK)
    p.centre('COP31 DEAL REJECTED - SPAIN INTO DAVIS CUP FINAL '
             '- CLOUD ONE BREACH', 942, 2, WHITE)
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
    os.makedirs(out, exist_ok=True)
    save_png(p, os.path.join(out, 'entry.png'))


if __name__ == '__main__':
    main()
