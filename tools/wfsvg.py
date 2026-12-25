"""UI-vázlat (wireframe) SVG generátor a WinForms feladatgyűjteményhez.
Használat: python3 tools/wfsvg.py img   (minden FIG-ábrát legenerál az img/ mappába)
Új ábra: új @fig függvény; koordináták px-ben, a kliensterület bal felső sarkától."""
from xml.sax.saxutils import escape as esc
import os, sys

INK = "#1b2330"; MUTED = "#5d6878"; LINE = "#8c97a6"; SOFT = "#f3f5f8"; RO = "#e9ecf1"
ACC = "#14506b"; ACC_SOFT = "#e6f0f4"; WHITE = "#ffffff"
FONT = "Inter, 'Segoe UI', Arial, sans-serif"
FS = 13

FONTDIR = "/usr/share/fonts/opentype/inter/"
_fonts = {}
def tw(text, size=FS, weight=400, italic=False):
    """Szövegszélesség px-ben, az Inter betűtípusból mérve (ha nincs meg, becslés)."""
    name = "Inter-Italic.otf" if italic else {400: "Inter-Regular.otf", 500: "Inter-Medium.otf", 600: "Inter-SemiBold.otf"}.get(weight, "Inter-Regular.otf")
    try:
        from PIL import ImageFont
        key = (name, size)
        if key not in _fonts:
            _fonts[key] = ImageFont.truetype(FONTDIR + name, size=round(size * 4))
        return _fonts[key].getlength(text) / 4
    except Exception:
        return len(text) * size * 0.55

class W:
    """Egy ablak vázlata. A koordináták a kliensterülethez képest értendők;
    a végén a tartalmat úgy toljuk el, hogy minden oldalon MARGIN px hely maradjon,
    és az ablak mérete ebből adódik (a konstruktor w, h paramétere csak tájékoztató)."""
    MARGIN = 22
    TB = 30  # címsor magassága
    def __init__(self, title, w=None, h=None, nomax=False, client=None):
        self.title = title
        self.nomax = nomax
        self.o = []
        self.box = None  # [minx, miny, maxx, maxy] kliens-koordinátában
        self.client = client  # (szélesség, magasság): rögzített kliensterület margó nélkül (Dock, Anchor ábráihoz)
        self.sides = []       # az ablak jobb oldalán álló megjegyzések
        self.feet = []        # az ablak alatt álló megjegyzések
    def a(self, s): self.o.append(s)
    def used(self, x, y, w, h):
        b = [x, y, x + w, y + h]
        if self.box is None: self.box = b
        else: self.box = [min(self.box[0], b[0]), min(self.box[1], b[1]), max(self.box[2], b[2]), max(self.box[3], b[3])]
    def text(self, x, y, s, size=FS, fill=INK, anchor="start", italic=False, weight=400):
        st = ' font-style="italic"' if italic else ''
        self.a(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{st}>{esc(s)}</text>')
    def Y(self, y): return y + self.TB
    # --- vezérlők ---
    def label(self, x, y, s):
        self.used(x, y + 2, tw(s), 17)
        self.text(x, self.Y(y) + 15, s)
    def dyn(self, x, y, w, s, h=22, size=FS):   # változó tartalmú Label
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{ACC_SOFT}" stroke="{ACC}" stroke-width="1" stroke-dasharray="4 3"/>')
        self.text(x + 8, y + h / 2 + size * 0.36, s, size=size, fill=ACC, italic=True)
    def textbox(self, x, y, w, s, readonly=False, h=24):
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{RO if readonly else WHITE}" stroke="{LINE}" stroke-width="1"/>')
        self.text(x + 7, y + 16, s, fill=MUTED, italic=True, size=12)
    def numeric(self, x, y, w, s, h=24):
        y0 = self.Y(y)
        self.textbox(x, y, w, s)
        bx = x + w - 18
        self.a(f'<line x1="{bx}" y1="{y0}" x2="{bx}" y2="{y0+h}" stroke="{LINE}"/>')
        self.a(f'<line x1="{bx}" y1="{y0+h/2}" x2="{x+w}" y2="{y0+h/2}" stroke="{LINE}"/>')
        self.a(f'<path d="M{bx+5} {y0+8} l4 -4 l4 4" fill="none" stroke="{MUTED}" stroke-width="1.3"/>')
        self.a(f'<path d="M{bx+5} {y0+16} l4 4 l4 -4" fill="none" stroke="{MUTED}" stroke-width="1.3"/>')
    def combo(self, x, y, w, s, h=24):
        y0 = self.Y(y)
        self.textbox(x, y, w, s)
        bx = x + w - 20
        self.a(f'<line x1="{bx}" y1="{y0}" x2="{bx}" y2="{y0+h}" stroke="{LINE}"/>')
        self.a(f'<path d="M{bx+6} {y0+10} l4 5 l4 -5" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
    def button(self, x, y, w, s, disabled=False, h=28):
        self.used(x, y, w, h); y = self.Y(y)
        dash = ' stroke-dasharray="4 3"' if disabled else ''
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{SOFT}" stroke="{LINE}" stroke-width="1.2"{dash}/>')
        self.text(x + w / 2, y + h / 2 + 4.5, s, anchor="middle", fill=(MUTED if disabled else INK), weight=500)
    def check(self, x, y, s, checked=False, disabled=False):
        self.used(x, y + 2, 21 + tw(s), 15); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y+2}" width="13" height="13" rx="2" fill="{WHITE}" stroke="{LINE if disabled else INK}" stroke-width="1.2"/>')
        if checked:
            self.a(f'<path d="M{x+3} {y+9} l3 3 l5 -6" fill="none" stroke="{ACC}" stroke-width="2"/>')
        self.text(x + 21, y + 13.5, s, fill=(MUTED if disabled else INK))
    def radio(self, x, y, s, selected=False):
        self.used(x, y + 2, 21 + tw(s), 15); y = self.Y(y)
        self.a(f'<circle cx="{x+7}" cy="{y+8.5}" r="6.5" fill="{WHITE}" stroke="{INK}" stroke-width="1.2"/>')
        if selected:
            self.a(f'<circle cx="{x+7}" cy="{y+8.5}" r="3.3" fill="{ACC}"/>')
        self.text(x + 21, y + 13.5, s)
    def group(self, x, y, w, h, title):
        self.used(x, y - 5, w, h + 5); y = self.Y(y)
        tl = tw(title, 12, weight=600) + 10
        self.a(f'<path d="M{x+8} {y} H{x} V{y+h} H{x+w} V{y} H{x+8+tl:.1f}" fill="none" stroke="{LINE}" stroke-width="1"/>')
        self.text(x + 13, y + 4.5, title, size=12, fill=MUTED, weight=600)
    def listbox(self, x, y, w, h, items):
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{WHITE}" stroke="{LINE}" stroke-width="1"/>')
        for i, it in enumerate(items):
            self.text(x + 8, y + 19 + i * 19, it, fill=(MUTED if it == '…' else INK), size=12.5)
    def big(self, x, y, s, size=22, weight=600):   # nagy betűs statikus felirat
        self.used(x, y, tw(s, size, weight=weight if weight in (400, 500, 600) else 600), size * 1.3)
        self.text(x, self.Y(y) + size, s, size=size, weight=weight)
    def colorbox(self, x, y, w, h, fill):           # színes (háttérszínű) Label
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{LINE}" stroke-width="0.8"/>')
    def area(self, x, y, w, h, lines, readonly=True):  # többsoros TextBox görgetősávval
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{RO if readonly else WHITE}" stroke="{LINE}" stroke-width="1"/>')
        self.a(f'<rect x="{x+w-14}" y="{y+1}" width="13" height="{h-2}" fill="{SOFT}" stroke="{LINE}" stroke-width="0.6"/>')
        self.a(f'<rect x="{x+w-11}" y="{y+16}" width="7" height="{max(12, h//3)}" rx="3" fill="{LINE}"/>')
        for i, ln in enumerate(lines):
            self.text(x + 8, y + 18 + i * 18, ln, size=12, fill=MUTED, italic=True)
    def panel(self, x, y, w, h):                      # Panel (tároló), vékony szaggatott keret
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{LINE}" stroke-width="1" stroke-dasharray="2 3"/>')
    def note(self, x, y, s, to=None):   # megjegyzés (nyíllal), nem része a felületnek
        self.used(x, y + 3, tw(s, 11.5, italic=True), 13)
        y = self.Y(y)
        self.text(x, y + 13, s, size=11.5, fill=ACC, italic=True)
        if to:
            tx, ty = to[0], self.Y(to[1])
            self.a(f'<path d="M{x-5} {y+9} L{tx} {ty}" stroke="{ACC}" stroke-width="1" fill="none" marker-end="url(#arr)"/>')
    def strip(self, x, y, w, h):                      # dokkolt Panel háttere (kitöltött sáv)
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SOFT}" stroke="{LINE}" stroke-width="1"/>')
    def status(self, x, y, w, h, s):                  # állapotsor: változó tartalmú, dokkolt Label
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{ACC_SOFT}" stroke="{LINE}" stroke-width="1"/>')
        self.text(x + 8, y + h / 2 + 4.5, s, fill=ACC, italic=True)
    def grid(self, x, y, cols, rows):                 # TableLayoutPanel cellahatárai (szaggatott)
        W_, H_ = sum(cols), sum(rows)
        self.used(x, y, W_, H_); y = self.Y(y)
        d = ' stroke="' + ACC + '" stroke-width="0.9" stroke-dasharray="3 3" fill="none"'
        self.a(f'<rect x="{x}" y="{y}" width="{W_}" height="{H_}"{d}/>')
        cx = x
        for c in cols[:-1]:
            cx += c; self.a(f'<path d="M{cx} {y} V{y+H_}"{d}/>')
        cy = y
        for r in rows[:-1]:
            cy += r; self.a(f'<path d="M{x} {cy} H{x+W_}"{d}/>')
    def table(self, x, y, cols, head, rows, h, right=(), checks=(), selected=None, row_h=22):
        """DataGridView: fejléc + sorok; right: jobbra igazított, checks: jelölőnégyzetes oszlopok indexe"""
        W_ = sum(cols); self.used(x, y, W_, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{W_}" height="{h}" fill="{RO}" stroke="{LINE}" stroke-width="1"/>')
        self.a(f'<rect x="{x}" y="{y}" width="{W_}" height="{row_h}" fill="{SOFT}" stroke="{LINE}" stroke-width="1"/>')
        for r, row in enumerate(rows):
            ry = y + row_h * (r + 1)
            self.a(f'<rect x="{x}" y="{ry}" width="{W_}" height="{row_h}" fill="{ACC_SOFT if r == selected else WHITE}" stroke="{LINE}" stroke-width="0.7"/>')
        cx = x
        for c, cw in enumerate(cols):
            if c: self.a(f'<path d="M{cx} {y} V{y + row_h * (len(rows) + 1)}" stroke="{LINE}" stroke-width="0.7"/>')
            for r, row in enumerate([head] + list(rows)):
                ty = y + row_h * r + 15.5; cell = row[c]
                if r and c in checks and cell != "…":
                    bx, by = cx + cw / 2 - 6, y + row_h * r + 5
                    self.a(f'<rect x="{bx}" y="{by}" width="12" height="12" rx="2" fill="{WHITE}" stroke="{INK}" stroke-width="1.1"/>')
                    if cell: self.a(f'<path d="M{bx+2.5} {by+6.5} l2.8 2.8 l4.6 -5.5" fill="none" stroke="{ACC}" stroke-width="1.9"/>')
                elif r and c in right: self.text(cx + cw - 7, ty, cell, size=12.5, anchor="end")
                else: self.text(cx + 7, ty, cell, size=12.5, weight=600 if r == 0 else 400)
            cx += cw
    def date(self, x, y, w, s, disabled=False):          # DateTimePicker
        y0 = self.Y(y)
        self.textbox(x, y, w, s, readonly=disabled)
        bx = x + w - 21
        self.a(f'<rect x="{bx}" y="{y0+6}" width="13" height="12" rx="1.5" fill="none" stroke="{MUTED}" stroke-width="1.2"/>')
        self.a(f'<path d="M{bx} {y0+10} h13 M{bx+4} {y0+4} v4 M{bx+9} {y0+4} v4" stroke="{MUTED}" stroke-width="1.2"/>')
    def track(self, x, y, w, pos, ticks=11):          # TrackBar (csúszka); pos: 0..1
        self.used(x, y, w, 34); y = self.Y(y)
        self.a(f'<rect x="{x + 6}" y="{y + 9}" width="{w - 12}" height="4" rx="2" fill="{RO}" stroke="{LINE}" stroke-width="1"/>')
        for i in range(ticks):
            tx = x + 10 + (w - 20) * i / (ticks - 1)
            self.a(f'<line x1="{tx:.1f}" y1="{y + 25}" x2="{tx:.1f}" y2="{y + 30}" stroke="{LINE}" stroke-width="1"/>')
        px = x + 10 + (w - 20) * pos
        self.a(f'<path d="M{px - 5:.1f} {y + 2} h10 v13 l-5 6 l-5 -6 z" fill="{ACC}"/>')
    def progress(self, x, y, w, pos, h=16):           # ProgressBar; pos: 0..1
        self.used(x, y, w, h); y = self.Y(y)
        self.a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{RO}" stroke="{LINE}" stroke-width="1"/>')
        self.a(f'<rect x="{x + 1}" y="{y + 1}" width="{(w - 2) * pos:.1f}" height="{h - 2}" rx="1" fill="{ACC}"/>')
    def smiley(self, x, y, d):                        # PictureBox a nyitott szemű smiley-val
        self.used(x, y, d, d); y = self.Y(y); r = d / 2; k = d / 200
        self.a(f'<rect x="{x}" y="{y}" width="{d}" height="{d}" fill="none" stroke="{LINE}" stroke-width="1" stroke-dasharray="4 3"/>')
        self.a(f'<circle cx="{x + r}" cy="{y + r}" r="{r - 3}" fill="#ffcc33" stroke="#c88c00" stroke-width="2"/>')
        for ex in (70, 130): self.a(f'<ellipse cx="{x + ex * k:.1f}" cy="{y + 79 * k:.1f}" rx="{12 * k:.1f}" ry="{17 * k:.1f}" fill="#3c2d14"/>')
        self.a(f'<path d="M{x + 56 * k:.1f} {y + 124 * k:.1f} Q{x + r:.1f} {y + 176 * k:.1f} {x + 144 * k:.1f} {y + 124 * k:.1f}" fill="none" stroke="#3c2d14" stroke-width="3" stroke-linecap="round"/>')
    def menubar(self, w, items, active=None):         # MenuStrip az ablak tetején; visszaadja a menüpontok helyét
        self.strip(0, 0, w, 28); x, xs = 12, []
        for i, t in enumerate(items):
            if i == active: self.a(f'<rect x="{x - 8}" y="{self.Y(3)}" width="{tw(t) + 16}" height="22" rx="2" fill="{ACC_SOFT}" stroke="{ACC}" stroke-width="1"/>')
            self.text(x, self.Y(19), t); xs.append(x - 8); x += tw(t) + 22
        return xs
    def menu(self, x, y, w, items):                   # lenyitott menü; elem: (felirat, billentyű) vagy None (elválasztó)
        h = sum(9 if it is None else 24 for it in items) + 8; self.used(x, y, w, h)
        self.a(f'<rect x="{x}" y="{self.Y(y)}" width="{w}" height="{h}" rx="2" fill="{WHITE}" stroke="{INK}" stroke-width="1"/>'); cy = y + 4
        for it in items:
            if it is None: self.a(f'<line x1="{x + 8}" y1="{self.Y(cy + 4)}" x2="{x + w - 8}" y2="{self.Y(cy + 4)}" stroke="{LINE}" stroke-width="1"/>'); cy += 9; continue
            self.text(x + 14, self.Y(cy + 16), it[0]); self.text(x + w - 12, self.Y(cy + 16), it[1], fill=MUTED, anchor="end", size=12); cy += 24
    def bars(self, x, y, w, h, title, labels, values, top, step):   # rajzolt oszlopdiagram
        self.used(x, y, w, h); left, t, bottom = x + 48, y + 44, y + h - 40; pw, ph = w - 64, bottom - t
        self.text(left + pw / 2, self.Y(y + 24), title, size=15, anchor="middle")
        for v in range(0, top + 1, step):
            gy = self.Y(bottom - ph * v / top)
            self.a(f'<line x1="{left}" y1="{gy:.1f}" x2="{left + pw}" y2="{gy:.1f}" stroke="{RO}" stroke-width="1"/>'); self.text(left - 8, gy + 4, str(v), size=11, fill=MUTED, anchor="end")
        slot = pw / len(values)
        for i, (l, v) in enumerate(zip(labels, values)):
            bh = ph * v / top; bx = left + i * slot + slot * 0.15; cx = left + (i + 0.5) * slot
            self.a(f'<rect x="{bx:.1f}" y="{self.Y(bottom - bh):.1f}" width="{slot * 0.7:.1f}" height="{bh:.1f}" fill="#4682b4"/>')
            self.text(cx, self.Y(bottom - bh - 6), str(v), size=11, anchor="middle")
            for k, part in enumerate(l.split(" ")): self.text(cx, self.Y(bottom + 16 + k * 13), part, size=11, anchor="middle")
    def side(self, y, s, to=None, elbow=False):   # megjegyzés az ablak jobb oldalán; to: a vezérlő pontja, ahová a nyíl mutat
        self.sides.append((y, s, to, elbow))       # elbow: a nyíl vízszintesen indul, majd függőlegesen ér célba
    def foot(self, x, s, to=None):    # megjegyzés az ablak alatt; to: a nyíl célpontja
        self.feet.append((x, s, to))
    def svg(self):
        m = self.MARGIN
        if self.client:
            minx, miny, maxx, maxy = 0, 0, self.client[0], self.client[1]
            m = 0
        else:
            minx, miny, maxx, maxy = self.box
        dx, dy = m - minx, m - miny
        w = round(maxx - minx + 2 * m)
        h = round(self.TB + maxy - miny + 2 * m)
        win_w, win_h = w, h
        extra = []
        if self.sides:
            sx = win_w + 26
            w = round(sx + max(tw(s, 11.5, italic=True) for _, s, _, _ in self.sides) + 4)
            for y, s, to, elbow in self.sides:
                ty = self.Y(y) + dy
                extra.append(f'<text x="{sx}" y="{ty + 4:.1f}" font-size="11.5" fill="{ACC}" text-anchor="start" font-weight="400" font-style="italic">{esc(s)}</text>')
                if to:
                    mid = f'H{to[0]+dx:.1f} V' if elbow else f'L{to[0]+dx:.1f} '
                    extra.append(f'<path d="M{sx-5} {ty} {mid}{self.Y(to[1])+dy:.1f}" stroke="{ACC}" stroke-width="1" fill="none" marker-end="url(#arr)"/>')
        if self.feet:
            fy = win_h + 30
            h = win_h + 38
            for x, s, to in self.feet:
                extra.append(f'<text x="{x+dx:.1f}" y="{fy}" font-size="11.5" fill="{ACC}" text-anchor="middle" font-weight="400" font-style="italic">{esc(s)}</text>')
                if to:
                    extra.append(f'<path d="M{x+dx:.1f} {fy-13} L{to[0]+dx:.1f} {self.Y(to[1])+dy:.1f}" stroke="{ACC}" stroke-width="1" fill="none" marker-end="url(#arr)"/>')
        head = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="{FONT}">',
                f'<defs><marker id="arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="{ACC}"/></marker></defs>',
                f'<rect x="0.75" y="0.75" width="{win_w-1.5}" height="{win_h-1.5}" rx="7" fill="{WHITE}" stroke="{INK}" stroke-width="1.5"/>',
                f'<path d="M0.75 7.75 a7 7 0 0 1 7 -7 H{win_w-7.75} a7 7 0 0 1 7 7 V{self.TB} H0.75 z" fill="{SOFT}"/>',
                f'<path d="M0.75 {self.TB} H{win_w-0.75}" stroke="{INK}" stroke-width="1"/>',
                f'<text x="14" y="20" font-size="13" font-weight="600" fill="{INK}">{esc(self.title)}</text>']
        bx = win_w - 22
        head.append(f'<path d="M{bx-4} 11 l8 8 M{bx+4} 11 l-8 8" stroke="{MUTED}" stroke-width="1.4"/>')
        if self.nomax:
            head.append(f'<path d="M{bx-30} 19 h8" stroke="{MUTED}" stroke-width="1.4"/>')
        else:
            head.append(f'<rect x="{bx-30}" y="11" width="8" height="8" fill="none" stroke="{MUTED}" stroke-width="1.3"/>')
            head.append(f'<path d="M{bx-56} 19 h8" stroke="{MUTED}" stroke-width="1.4"/>')
        body = [f'<g transform="translate({dx:.1f} {dy:.1f})">'] + self.o + ['</g>']
        if self.client:   # a kliensterületen túllógó rajz levágása, majd a keret újrarajzolása fölé
            body = [f'<clipPath id="cl"><rect x="0.75" y="{self.TB}" width="{win_w-1.5}" height="{win_h-self.TB-0.75}" rx="0"/></clipPath>',
                    f'<g clip-path="url(#cl)">'] + body + ['</g>',
                    f'<rect x="0.75" y="0.75" width="{win_w-1.5}" height="{win_h-1.5}" rx="7" fill="none" stroke="{INK}" stroke-width="1.5"/>']
        return "\n".join(head + body + extra + ['</svg>']) + "\n"

FIG = {}
def fig(f): FIG[f.__name__] = f; return f

@fig
def terms():
    w = W("Regisztráció", 460, 190)
    w.label(20, 22, "Név:"); w.textbox(70, 18, 360, "név")
    w.check(20, 66, "Elolvastam és elfogadom a házirendet.")
    w.button(150, 110, 150, "Regisztrálok", disabled=True)
    w.note(320, 108, "induláskor tiltva")
    return w
@fig
def fonts():
    w = W("Betűstílusok", 460, 220)
    w.dyn(20, 18, 420, "A szó elszáll, az írás megmarad.", h=44, size=17)
    w.check(40, 86, "Félkövér"); w.check(40, 116, "Dőlt"); w.check(40, 146, "Aláhúzott")
    return w
@fig
def vat():
    w = W("Áfás számla", 460, 290)
    w.group(20, 16, 420, 52, "Áfakulcs")
    for i, (t, s) in enumerate([("27%", True), ("18%", False), ("5%", False), ("0%", False)]):
        w.radio(40 + i * 100, 36, t, s)
    for i, (cap, role, ro) in enumerate([("Nettó ár:", "nettó ár", False), ("Áfa érték:", "áfa érték", True), ("Bruttó ár:", "bruttó ár", True)]):
        y = 92 + i * 40
        w.label(20, y + 4, cap); w.textbox(120, y, 170, role, readonly=ro); w.label(298, y + 4, "Ft")
        if ro: w.note(330, y + 4, "csak olvasható")
    w.button(150, 214, 140, "Számol")
    return w
@fig
def sport():
    w = W("Sportolás", 460, 300)
    w.group(20, 16, 190, 100, "Terep")
    w.radio(36, 36, "sík", True); w.radio(36, 64, "emelkedő")
    w.group(230, 16, 210, 100, "Sportág")
    w.radio(246, 36, "gyaloglás", True); w.radio(246, 62, "biciklizés"); w.radio(246, 88, "kocogás")
    w.label(20, 144, "Időtartam:"); w.numeric(110, 140, 100, "időtartam"); w.label(218, 144, "perc")
    w.button(110, 186, 140, "Számol")
    w.label(20, 236, "Elégetett energia:"); w.dyn(150, 232, 150, "eredmény")
    return w
@fig
def coffee():
    w = W("Kávéautomata", 460, 270)
    w.group(20, 16, 190, 110, "Italok")
    w.radio(36, 36, "Kávé", True); w.radio(36, 64, "Kakaó"); w.radio(36, 92, "Tea")
    w.group(230, 16, 210, 110, "Hozzávalók")
    w.check(246, 36, "Cukor"); w.check(246, 64, "Tej"); w.check(246, 92, "Citrom", disabled=True)
    w.note(300, 134, "csak teához", to=(290, 108))
    w.label(20, 164, "Fizetendő:"); w.textbox(110, 160, 130, "összeg", readonly=True); w.label(248, 164, "Ft")
    w.button(110, 206, 130, "OK")
    return w
@fig
def lottery():
    w = W("Lottósorsolás", 460, 330)
    w.label(20, 22, "Játék:"); w.combo(80, 18, 300, "játéktípus")
    w.button(80, 62, 140, "Sorsolás", disabled=True)
    w.note(236, 66, "amíg nincs választott játék")
    w.listbox(80, 108, 140, 180, ["05", "12", "37", "…"])
    w.note(236, 116, "kihúzott számok, növekvő sorrendben")
    return w
@fig
def exchange():
    w = W("Valutaváltó", 460, 310)
    w.group(20, 16, 420, 50, "Irány")
    w.radio(40, 34, "Vétel", True); w.radio(220, 34, "Eladás")
    w.label(20, 94, "Valuta:"); w.combo(150, 90, 130, "valuta")
    w.label(20, 134, "Árfolyam:"); w.textbox(150, 130, 130, "árfolyam", readonly=True); w.label(288, 134, "Ft")
    w.dyn(20, 170, 120, "összeg felirat"); w.textbox(150, 170, 130, "összeg"); w.dyn(288, 170, 60, "kód")
    w.dyn(20, 210, 120, "eredm. felirat"); w.textbox(150, 210, 130, "eredmény", readonly=True); w.label(288, 214, "Ft")
    w.button(150, 250, 130, "OK")
    return w
@fig
def legend():
    w = W("Jelmagyarázat", 460, 262)
    w.label(20, 14, "statikus felirat");                 w.dyn(230, 12, 200, "változó tartalmú felirat")
    w.textbox(20, 52, 190, "szövegmező: mire való");     w.textbox(230, 52, 200, "csak olvasható mező", readonly=True)
    w.numeric(20, 92, 190, "NumericUpDown");             w.combo(230, 92, 200, "ComboBox")
    w.button(20, 132, 190, "gomb");                      w.button(230, 132, 200, "letiltott gomb", disabled=True)
    w.check(20, 178, "CheckBox"); w.check(130, 178, "bepipálva", checked=True)
    w.radio(230, 178, "RadioButton"); w.radio(350, 178, "kiválasztva", True)
    w.note(20, 206, "megjegyzés a vázlathoz (nem része a felületnek)")
    return w

# ---------- 01. fejezet ----------
@fig
def hello():
    w = W("Helló Világ!")
    w.big(20, 14, "Helló Világ!", size=26)
    w.button(70, 72, 130, "Köszönj!")
    return w
@fig
def mouse():
    w = W("Gomb-események")
    w.label(0, 0, " " * 1)
    w.button(60, 40, 200, "Kattints rám!", h=56)
    w.used(0, 0, 320, 136)
    return w
@fig
def colors():
    w = W("Színező")
    w.label(20, 12, "Kattints valamelyik színes téglalapra!")
    for i, (c, n) in enumerate([("#afeeee", "PaleTurquoise"), ("#00ff7f", "SpringGreen"), ("#008080", "Teal"), ("#ee82ee", "Violet")]):
        w.colorbox(90, 46 + i * 34, 140, 24, c); w.note(244, 50 + i * 34, n)
    w.button(20, 194, 120, "Alaphelyzet"); w.button(190, 194, 120, "Kilép")
    return w
def _format(w, tidy):
    w.dyn(20, 14, 430, "Helló világ!", h=40, size=15)
    rows = [["Kék betű", "Fehér háttér", "Töröl"], ["Balra", "Középre", "Jobbra"], ["Nagybetűs", "Nagyít", "Kicsinyít"]]
    for r, row in enumerate(rows):
        for c, t in enumerate(row):
            if tidy: w.button(20 + c * 148, 72 + r * 38, 134, t)
            else: w.button(20 + c * 150 + (r * 7 % 13) - (c * 5 % 9), 72 + r * 38 + (c * 4 % 7), [110, 128, 96][(r + c) % 3], t)
    if tidy:
        w.button(20, 200, 134, "Alaphelyzet"); w.button(316, 200, 134, "Kilép")
    else:
        w.button(20, 200, 134, "Alaphelyzet"); w.button(316, 200, 134, "Kilép")
    return w
@fig
def format():
    return _format(W("Szöveg formázás"), False)
@fig
def tidy():
    w = _format(W("Szöveg formázás", nomax=True), True)
    w.note(20, 240, "egyforma méret, egy vonalban, egyenlő távolság; nincs teljes képernyő gomb")
    return w

# ---------- 02. fejezet ----------
@fig
def operations():
    w = W("Alapműveletek")
    w.label(20, 12, "1. adat:"); w.label(240, 12, "2. adat:")
    w.textbox(20, 34, 190, "első szám"); w.textbox(240, 34, 190, "második szám")
    w.dyn(130, 78, 190, "Művelet eredménye:")
    w.textbox(130, 106, 190, "eredmény", readonly=True)
    w.button(20, 150, 140, "Összeadás"); w.button(290, 150, 140, "Kivonás")
    w.button(20, 186, 140, "Szorzás"); w.button(290, 186, 140, "Osztás")
    w.button(155, 230, 140, "Kilépés")
    return w
@fig
def form_keys():
    w = W("Jelentkezés")
    for i, (cap, role) in enumerate([("Név:", "név"), ("E-mail:", "e-mail"), ("Telefon:", "telefon")]):
        w.label(20, 16 + i * 36, cap); w.textbox(130, 12 + i * 36, 250, role); w.note(392, 17 + i * 36, f"{i + 1}.")
    w.label(20, 124, "Születési év:"); w.numeric(130, 120, 90, "év"); w.note(392, 125, "4.")
    w.button(70, 168, 140, "Jelentkezem"); w.button(240, 168, 120, "Törlés")
    w.note(100, 204, "5. · Enter"); w.note(270, 204, "6. · Esc")
    return w
@fig
def interval():
    w = W("Intervallum")
    w.label(20, 12, "Alsó határ:"); w.label(200, 12, "Felső határ:")
    w.numeric(20, 34, 120, "-2"); w.numeric(200, 34, 120, "12")
    w.label(20, 78, "A vizsgált szám:")
    w.numeric(20, 100, 120, "8"); w.button(200, 98, 130, "Megállapít")
    w.dyn(20, 146, 310, "Benne van az intervallumban.")
    return w
@fig
def dice():
    w = W("Kockadobások")
    w.label(20, 16, "Hány kockadobást kérsz?"); w.numeric(200, 12, 90, "78")
    w.area(20, 52, 410, 110, ["5 6 4 3 6 1 2 5 5 5 2 4 3 1 6 5 4 …", "1 1 4 6 3 2 1 2 1 3 4 3 4 5 3 6 …"])
    w.note(20, 168, "többsoros, görgethető, csak olvasható")
    w.dyn(20, 198, 230, "Összeg: 263, átlag: 3,37"); w.button(300, 196, 130, "Dobás")
    return w
def _listwin(w, placeholder, items, b1, b2, count):
    w.textbox(20, 14, 220, placeholder); w.button(260, 12, 160, "Hozzáad")
    w.listbox(20, 54, 220, 150, items)
    w.button(260, 54, 160, b1)
    if b2: w.button(260, 92, 160, b2)
    w.dyn(20, 214, 110, count)
    return w
@fig
def shopping():
    return _listwin(W("Bevásárlólista"), "új tétel neve", ["alma", "kenyér", "tej", "…"], "Kijelölt törlése", "Összes törlése", "3 tétel")
@fig
def scores():
    w = W("Dolgozatpontok")
    w.label(20, 16, "Név:"); w.textbox(100, 12, 230, "név")
    w.label(20, 52, "Pontszám:"); w.numeric(100, 48, 90, "0"); w.button(210, 46, 120, "Rögzít")
    w.listbox(20, 88, 310, 110, ["Kiss Anna – 78 pont", "Nagy Bence – 64 pont", "…"])
    w.button(20, 212, 130, "Statisztika"); w.dyn(166, 214, 230, "Átlag: 71,00 · legjobb: 78")
    return w
@fig
def rps():
    w = W("Kő-papír-olló")
    w.label(20, 18, "Játékos:"); w.label(20, 64, "Gép:")
    for i, t in enumerate(["Kő", "Papír", "Olló"]):
        w.button(100 + i * 96, 12, 84, t); w.button(100 + i * 96, 58, 84, t, disabled=True)
    w.note(384, 64, "tiltva")
    w.dyn(20, 108, 200, "Játékos: 2 – Gép: 1")
    return w
@fig
def guess():
    w = W("Számkitaláló")
    w.label(20, 12, "Gondoltam egy számra 1 és 20 között. Tippelj!")
    w.panel(16, 40, 438, 84)
    for i in range(20):
        w.button(24 + (i % 10) * 42, 48 + (i // 10) * 36, 38, str(i + 1), disabled=(i + 1) in (10, 15))
    w.note(24, 128, "Panel; a 10 és a 15 már tipp volt, ezért tiltva")
    w.dyn(20, 156, 160, "Tippek száma: 3")
    return w

# ---------- 04. fejezet ----------
@fig
def classlist():
    return _listwin(W("Osztálynévsor"), "új tanuló neve", ["Balogh Réka", "Fekete Márton", "…"], "Kijelölt törlése", None, "8 tanuló")
@fig
def capitals():
    w = W("Fővárosok")
    w.dyn(20, 12, 400, "Mi Szlovákia fővárosa?", h=30, size=15)
    w.textbox(20, 60, 230, "válasz"); w.button(270, 58, 150, "Ellenőriz")
    w.dyn(20, 104, 230, "Helyes!"); w.button(270, 102, 150, "Következő", disabled=True)
    w.note(270, 134, "ellenőrzés után aktív")
    w.dyn(20, 160, 160, "Pontszám: 3 / 4")
    return w
@fig
def courses():
    w = W("Nyelvtanfolyam")
    w.label(20, 16, "Név:"); w.textbox(130, 12, 250, "név")
    w.label(20, 52, "Születési év:"); w.numeric(130, 48, 90, "2008")
    w.label(20, 88, "Nyelv:"); w.combo(130, 84, 160, "nyelv")
    w.label(20, 124, "Szint:"); w.combo(130, 120, 160, "szint")
    w.button(130, 160, 160, "Jelentkezés")
    w.listbox(20, 202, 400, 92, ["Kiss Anna (2008) – angol, kezdő", "Molnár Dávid (1990) – német, haladó", "…"])
    w.button(130, 306, 160, "Szétválogatás")
    return w

@fig
def todo():
    w = W("Teendők", nomax=True)
    w.textbox(20, 14, 240, "új teendő"); w.button(276, 12, 110, "Hozzáad")
    w.listbox(20, 54, 240, 88, ["tej, kenyér megvenni", "matek házi: 23/4", "biciklit megpumpálni", "…"])
    w.button(276, 54, 110, "Kész")
    w.dyn(20, 152, 100, "3 teendő")
    w.dyn(20, 182, 366, "Mentés helye: C:\\Users\\…\\TodoGUI\\tasks.txt")
    return w

# ---------- 05. fejezet ----------
@fig
def resizable():
    cw, ch = 540, 320
    w = W("Osztálynévsor", client=(cw, ch))
    w.textbox(20, 14, cw - 220, "új tanuló neve"); w.button(cw - 180, 12, 160, "Hozzáad")
    w.listbox(20, 54, cw - 220, ch - 100, ["Balogh Réka", "Fekete Márton", "Horváth Lili", "…"])
    w.button(cw - 180, 54, 160, "Kijelölt törlése")
    w.dyn(20, ch - 36, 110, "8 tanuló")
    w.side(26, "a gombok a jobb szélhez tapadnak", to=(cw - 20, 26))
    w.side(47, "a mező szélesedik", to=(cw - 230, 38), elbow=True)
    w.side(170, "minden irányban nő", to=(cw - 200, 170))
    w.side(ch - 25, "lent marad", to=(130, ch - 25))
    return w
@fig
def docked():
    cw, ch = 470, 330
    w = W("Olvasmánylista", client=(cw, ch))
    w.strip(0, 0, cw, 46)
    w.label(12, 13, "Keresés:"); w.textbox(80, 11, cw - 80 - 128, "szerző vagy cím részlete"); w.button(cw - 112, 9, 100, "Keres")
    w.listbox(0, 46, cw, ch - 46 - 26, ["Arany János: Toldi", "Arany János: Toldi estéje", "Babits Mihály: Jónás könyve",
                                         "Fekete István: Tüskevár", "Fekete István: Vuk", "Gárdonyi Géza: Egri csillagok", "…"])
    w.status(0, ch - 26, cw, 26, "30 / 30 olvasmány")
    w.side(23, "Panel · Dock = Top", to=(cw - 4, 23))
    w.side(190, "ListBox · Dock = Fill", to=(cw - 30, 190))
    w.side(ch - 13, "Label · Dock = Bottom", to=(cw - 30, ch - 13))
    return w
@fig
def tableform():
    cw, ch = 470, 350
    w = W("Hibabejelentő", client=(cw, ch))
    pad = 12; c0 = 96; c1 = cw - 2 * pad - c0
    rows = [36, 36, 36, ch - 2 * pad - 3 * 36 - 46, 46]
    w.grid(pad, pad, [c0, c1], rows)
    x1 = pad + c0 + 4; fw = c1 - 8
    y = pad
    for cap, role in [("Név:", "név"), ("E-mail:", "e-mail cím"), ("Kategória:", "kategória")]:
        w.label(pad + 4, y + 8, cap)
        if cap == "Kategória:": w.combo(x1, y + 6, 200, role)
        else: w.textbox(x1, y + 6, fw, role)
        y += 36
    w.label(pad + 4, y + 6, "Leírás:")
    w.area(x1, y + 4, fw, rows[3] - 8, ["mi a hiba, melyik teremben"], readonly=False)
    y += rows[3]
    w.button(pad + c0 + c1 - 4 - 110, y + 9, 110, "Küldés")
    for i, yy in enumerate([pad + 18, pad + 54, pad + 90]):
        w.side(yy, f"{i + 1}. sor: AutoSize")
    w.side(pad + 108 + rows[3] / 2, "4. sor: Percent 100%")
    w.side(pad + 108 + rows[3] + 23, "5. sor: AutoSize")
    w.foot(pad + c0 / 2, "1. oszlop: AutoSize")
    w.foot(pad + c0 + c1 / 2, "2. oszlop: Percent 100%")
    return w

# ---------- 06. fejezet ----------
_PUPILS = [["Nemes Kinga", "07248945687"], ["Cseke Dalma", "07337590148"], ["Deák Nóra", "04423224617"], ["…", "…"]]
@fig
def students_by_city():
    w = W("Tanulók településenként")
    w.label(20, 16, "Település:"); w.combo(100, 12, 180, "település")
    w.table(20, 52, [210, 170], ["Név", "Azonosító"], _PUPILS, 132)
    w.dyn(20, 198, 160, "Vác: 4 tanuló")
    return w
def _card(w, edit):
    w.label(20, 16, "Település:"); w.combo(100, 12, 170, "település")
    w.table(20, 52, [140, 116], ["Név", "Azonosító"], _PUPILS, 176 if edit else 132, selected=0)
    w.group(300, 16, 336, 232 if edit else 212, "Tanuló adatai")
    rows = [("Azonosító:", [(150, "azonosító", True)]), ("Név:", [(210, "név", not edit)]), ("Született:", None),
            ("Osztály:", [(70, "osztály", not edit)]), ("Irsz., település:", [(54, "irsz.", not edit), (150, "település", not edit)]),
            ("Utca, házszám:", [(210, "utca, házszám", not edit)])]
    step = 30 if edit else 32
    for i, (cap, fields) in enumerate(rows):
        y = 30 + i * step
        w.label(314, y + 4, cap); x = 414
        if fields is None: w.date(x, y, 210, "dátum", disabled=not edit); continue
        for fw, role, ro in fields: w.textbox(x, y, fw, role, readonly=ro); x += fw + 6
    if edit:
        w.check(314, 214, "az azonosító is változik"); w.button(486, 210, 138, "Módosítás mentése")
    w.dyn(20, 236 if edit else 206, 250, "Nemes Kinga adatai elmentve." if edit else "Nemes Kinga adatai")
    return w
@fig
def student_card():
    return _card(W("Tanulói adatlap"), False)
@fig
def student_editor():
    return _card(W("Tanulók adatainak kezelése"), True)
@fig
def electives():
    w = W("Fakultáció")
    w.group(16, 12, 300, 196, "Tantárgy szerint"); w.combo(28, 26, 276, "tantárgy")
    w.table(28, 60, [186, 90], ["Tanuló", "Osztályzat"], [["Hegedűs Ilona", "2"], ["Halmos Miklós", "4"], ["Nemes Kinga", "5"]], 134)
    w.group(330, 12, 300, 196, "Tanuló szerint"); w.combo(342, 26, 276, "tanuló")
    w.table(342, 60, [186, 90], ["Tantárgy", "Osztályzat"], [["matematika", "2"], ["történelem", "3"], ["informatika", "5"]], 134)
    w.group(16, 226, 614, 48, "Új jelentkezés")
    w.label(28, 240, "Név:"); w.textbox(62, 238, 150, "név")
    w.label(224, 240, "Tantárgy:"); w.combo(288, 238, 120, "tantárgy")
    w.label(420, 240, "Osztályzat:"); w.numeric(494, 238, 44, "5"); w.button(550, 236, 70, "Rögzít")
    w.dyn(16, 286, 400, "Hegedűs Ilona, matematika: 3")
    w.note(28, 172, "az Osztályzat oszlop szerkeszthető"); w.note(342, 172, "csak olvasható")
    return w
@fig
def countries():
    cw, ch = 620, 270
    w = W("Európa országai", client=(cw, ch))
    w.strip(0, 0, cw, 46)
    w.label(12, 13, "Keresés:"); w.textbox(74, 11, 290, "ország vagy főváros részlete"); w.check(380, 14, "csak EU-tagok"); w.button(cw - 102, 9, 90, "Keres")
    w.table(0, 46, [150, 140, 125, 135, 70], ["Ország", "Főváros", "Terület (km²)", "Lakosság (fő)", "EU-tag"],
            [["Albánia", "Tirana", "28 748", "2 794 000", False], ["Andorra", "Andorra la Vella", "468", "80 000", False],
             ["Ausztria", "Bécs", "83 878", "9 155 000", True], ["Belarusz", "Minszk", "207 600", "9 156 000", False],
             ["Belgium", "Brüsszel", "30 528", "11 764 000", True], ["…", "…", "…", "…", "…"]], ch - 46 - 26, right=(2, 3), checks=(4,))
    w.status(0, ch - 26, cw, 26, "45 ország, összesen 605 024 764 lakos")
    return w
@fig
def color_mixer():
    w = W("Színkeverő")
    for i, (cap, v, val) in enumerate([("Piros:", 30 / 255, "30"), ("Zöld:", 144 / 255, "144"), ("Kék:", 1, "255"), ("Méret:", 70 / 150, "120 px")]):
        y = 14 + i * 42
        w.label(20, y, cap); w.track(74, y, 250, v); w.dyn(338, y, 62, val)
    w.colorbox(430, 14, 120, 120, "#1e90ff"); w.dyn(430, 142, 120, "#1E90FF")
    return w
@fig
def smiley():
    w = W("Smiley")
    w.label(20, 14, "A smiley neve:"); w.textbox(120, 12, 180, "név")
    w.panel(20, 50, 400, 210); w.smiley(170, 105, 100)
    w.note(34, 70, "Panel: ezen belül ugrál")
    return w
@fig
def stopwatch():
    w = W("Stopper")
    w.dyn(20, 12, 320, "00:07.3", h=50, size=26)
    w.button(20, 76, 100, "Megállít"); w.button(130, 76, 100, "Részidő"); w.button(240, 76, 100, "Nulláz")
    w.listbox(20, 118, 320, 84, ["2. részidő: 00:05.8", "1. részidő: 00:02.4"])
    return w
@fig
def jumping_button():
    w = W("Ugráló gomb – találat: 3, hátravan: 21 mp")
    w.label(20, 14, "Sebesség:"); w.track(92, 14, 220, 3 / 9, ticks=10); w.button(330, 14, 110, "Új játék", disabled=True)
    w.progress(20, 58, 420, 0.7); w.panel(20, 86, 420, 190); w.button(268, 178, 80, "Kapj el!")
    return w
@fig
def quiz():
    w = W("Kvíz")
    w.dyn(20, 14, 130, "3. kérdés / 10"); w.button(380, 11, 110, "Új játék", disabled=True)
    w.progress(20, 52, 470, 0.62); w.dyn(20, 82, 470, "Melyik város Ausztrália fővárosa?", h=44, size=15)
    for i, t in enumerate(["Sydney", "Canberra", "Perth", "Melbourne"]): w.button(20 + (i % 2) * 240, 142 + (i // 2) * 44, 230, t, h=36)
    w.dyn(20, 238, 130, "Pontszám: 2")
    return w
@fig
def notepad():
    w = W("*levél.txt – Jegyzettömb", client=(520, 250))
    w.text(300, w.Y(56), "Szia Anna!", size=13); w.text(300, w.Y(76), "Holnap 5-kor a téren?", size=13)
    xs = w.menubar(520, ["Fájl", "Formátum"], active=0)
    w.menu(xs[0], 28, 220, [("Új", "Ctrl+N"), ("Megnyitás…", "Ctrl+O"), ("Mentés", "Ctrl+S"), ("Mentés másként…", ""), None, ("Kilépés", "")])
    return w
@fig
def image_viewer():
    cw, ch = 640, 300
    w = W("Képnézegető", client=(cw, ch))
    w.a(f'<rect x="0" y="{w.Y(0)}" width="{cw}" height="{ch - 46}" fill="#20242c"/>')
    w.a(f'<rect x="150" y="{w.Y(0)}" width="340" height="{ch - 46}" fill="#8fbbe0"/><circle cx="410" cy="{w.Y(60)}" r="24" fill="#ffd95a"/><path d="M150 {w.Y(ch - 46)} L150 {w.Y(190)} L250 {w.Y(90)} L330 {w.Y(180)} L380 {w.Y(140)} L490 {w.Y(220)} L490 {w.Y(ch - 46)} z" fill="#5b7f5e"/>')
    w.strip(0, ch - 46, cw, 46); y = ch - 37
    w.button(10, y, 86, "Mappa…"); w.button(108, y, 70, "Előző"); w.button(184, y, 88, "Következő"); w.button(288, y, 80, "Megállít")
    w.numeric(378, y + 2, 44, "3"); w.label(428, y + 4, "mp/kép"); w.dyn(484, y + 3, 146, "2 / 12: hegyek.jpg")
    return w
@fig
def buffet():
    w = W("Büfé")
    w.table(20, 14, [150, 76, 96, 100], ["Termék", "Ár (Ft)", "Eladott (db)", "Bevétel (Ft)"],
            [["sajtos pogácsa", "250", "142", "35 500"], ["kakaós csiga", "450", "86", "38 700"], ["túrós batyu", "480", "47", "22 560"], ["…", "…", "…", "…"]], 150, right=(1, 2, 3), selected=0)
    w.button(456, 14, 110, "Új termék…"); w.button(456, 50, 110, "Módosít…"); w.button(456, 86, 110, "Töröl"); w.button(456, 136, 110, "Diagram"); w.note(456, 170, "a 8.4-ben kerül ide")
    w.dyn(20, 176, 300, "10 termék, összes bevétel: 332 890 Ft")
    return w
@fig
def product():
    w = W("Termék módosítása")
    for i, cap in enumerate(["Termék neve:", "Ár (Ft):", "Eladott (db):"]): w.label(20, 14 + i * 34, cap)
    w.textbox(130, 12, 186, "termék neve"); w.numeric(130, 46, 90, "250"); w.numeric(130, 80, 90, "142")
    w.button(130, 122, 88, "OK"); w.button(228, 122, 88, "Mégse")
    return w
@fig
def chart():
    w = W("Diagram", client=(690, 300))
    w.bars(0, 0, 690, 300, "Eladott darabszám", ["sajtos pogácsa", "kakaós csiga", "túrós batyu", "perec", "szendvics", "müzliszelet", "alma", "ásványvíz", "almalé", "tea"],
           [142, 86, 47, 64, 118, 55, 38, 157, 73, 91], 160, 20)
    return w
@fig
def letters():
    cw, ch = 560, 270
    w = W("Betűstatisztika", client=(cw, ch))
    w.menubar(cw, ["Fájl"])
    w.area(16, 42, 280, 186, ["A betűk gyakorisága", "", "A magyar szövegekben az e a", "leggyakoribb betű, utána az a és", "a t következik. …"])
    w.table(310, 42, [70, 80, 84], ["Betű", "Darab", "Arány"], [["a", "56", "11,1%"], ["e", "51", "10,1%"], ["s", "32", "6,3%"], ["…", "…", "…"]], 146, right=(1, 2))
    w.button(310, 200, 234, "Diagram"); w.dyn(16, 238, 330, "sample_text.txt: 633 karakter, 505 betű, 33 féle")
    return w
def _search(w):
    w.label(20, 15, "Faj:"); w.combo(54, 11, 124, "(minden faj)"); w.label(192, 15, "Név:"); w.textbox(228, 11, 104, "névrészlet")
    w.button(342, 9, 70, "Keres"); w.check(426, 15, "csak a gazdára várók")
def _animals(w, cols, h, n, selected=None):
    head = ["Név", "Faj", "Született", "Érkezett", "Gazdához került"]
    rows = [["Bodri", "kutya", "2019", "2026. 02. 11.", "–"], ["Bodri", "kutya", "2024", "2026. 06. 16.", "–"], ["Cirmos", "macska", "2022", "2026. 03. 02.", "–"],
            ["Csibész", "kutya", "2025", "2026. 11. 08.", "–"], ["Füles", "nyúl", "2025", "2026. 07. 31.", "2026. 09. 06."], ["Lusta", "macska", "2016", "2026. 10. 03.", "–"],
            ["Mici", "macska", "?", "2026. 06. 21.", "–"]][:n] + [["…"] * 5]
    w.table(20, 48, cols, head[:len(cols)], [r[:len(cols)] for r in rows], h, right=(2,), selected=selected)
@fig
def shelter():
    w = W("Állatmenhely")
    _search(w); _animals(w, [120, 90, 80, 110, 130], 206, 7); w.dyn(20, 262, 130, "16 állat")
    return w
def _details(edit):
    w = W("Állatmenhely")
    _search(w); _animals(w, [90, 74, 76], 262 if edit else 226, 7, selected=2)
    w.a(f'<rect x="280" y="{w.Y(48)}" width="132" height="92" fill="#f4e3c3" stroke="{LINE}" stroke-width="1"/>')
    w.used(280, 48, 132, 92); w.text(346, w.Y(98), "(kép)", anchor="middle")
    w.table(280, 152, [96, 150, 84], ["Dátum", "Kezelés", "Költség (Ft)"], [["2026. 03. 03.", "általános vizsgálat", "6 500"], ["2026. 03. 20.", "ivartalanítás", "22 000"]], 88, right=(2,))
    w.dyn(280, 248 if edit else 252, 330, "Cirmos: 2 kezelés, összesen 28 500 Ft")
    if edit:
        w.button(490, 48, 120, "Gazdához került")
        w.textbox(280, 284, 160, "új kezelés"); w.numeric(448, 284, 76, "0"); w.button(534, 282, 76, "Rögzít")
    w.dyn(20, 320 if edit else 284, 130, "16 állat")
    return w
@fig
def shelter_details(): return _details(False)
@fig
def shelter_edit(): return _details(True)

if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for n, f in FIG.items():
        open(os.path.join(out, f"wf_{n}.svg"), "w").write(f().svg())
    print("ok", len(FIG))
