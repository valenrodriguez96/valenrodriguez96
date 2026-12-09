import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F = os.path.expanduser("~/Library/Fonts/")

class Outliner:
    def __init__(self, path):
        self.f = TTFont(F + path); self.gs = self.f.getGlyphSet(); self.cmap = self.f.getBestCmap()
        self.upm = self.f["head"].unitsPerEm
    def adv(self, ch, size): return self.f["hmtx"][self.cmap[ord(ch)]][0] * size / self.upm
    def path(self, text, x, y, size, track=0):
        s = size / self.upm; pen = SVGPathPen(self.gs); cx = x
        for ch in text:
            g = self.cmap.get(ord(ch))
            if g is None: continue
            self.gs[g].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
            cx += self.f["hmtx"][g][0] * s + track
        return pen.getCommands(), cx - x

def build(v, theme):
    fg, muted, pink = theme
    L1, L2 = v.get("l1", "I’m just a girl."), "living in an AI world"
    head = Outliner(v["font"]); mono = Outliner("AzeretMono-Medium.ttf")
    MS = 54; CW = mono.adv("a", MS); X0 = 84; Y1 = v.get("y1", 124); Y2 = 210; N = len(L2)
    d1, w1 = head.path(L1, X0 + v.get("dx", 0), Y1, v["size"], v.get("track", 0))
    appear = [10 + i*1.3 for i in range(N)]; vanish = [80 + (N-1-i)*0.6 for i in range(N)]; e = .01
    css = [".l1{animation:in 10s ease-out infinite}@keyframes in{0%{opacity:0;transform:translateY(6px)}6%,94%{opacity:1;transform:none}100%{opacity:0}}",
           ".cur{animation:cur 10s step-end infinite}.blink{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}",
           ".tw{transform-box:fill-box;transform-origin:center;animation:tw 3.2s ease-in-out infinite}@keyframes tw{0%,100%{opacity:.15;transform:scale(.6) rotate(0)}50%{opacity:1;transform:scale(1) rotate(45deg)}}"]
    for i in range(N):
        css.append(f".c{i}{{animation:c{i} 10s linear infinite}}@keyframes c{i}{{0%,{appear[i]-e:.2f}%{{opacity:0}}{appear[i]:.2f}%,{vanish[i]:.2f}%{{opacity:1}}{vanish[i]+e:.2f}%,100%{{opacity:0}}}}")
    ev = sorted([(a,1) for a in appear] + [(b,-1) for b in vanish]); kf, n = ["0%{transform:translateX(0)}"], 0
    for t, dd in ev: n += dd; kf.append(f"{t:.2f}%{{transform:translateX({n*CW:.1f}px)}}")
    css.append("@keyframes cur{" + "".join(kf) + "100%{transform:translateX(0)}}")
    css.append("@media (prefers-reduced-motion: reduce){*{animation:none!important}}")
    chars = ""
    for i, ch in enumerate(L2):
        if ch == " ": continue
        d, _ = mono.path(ch, X0 + i*CW, Y2, MS)
        chars += f'<path class="c{i}" fill="{pink if i in (13,14) else muted}" d="{d}"/>'
    star = "M0,-11 C1.5,-2 2,-1.5 11,0 C2,1.5 1.5,2 0,11 C-1.5,2 -2,1.5 -11,0 C-2,-1.5 -1.5,-2 0,-11Z"
    sx = max(X0 + w1 + 60, X0 + N*CW + 80)
    stars = [(sx+60,78,1.4,"0s"),(sx+142,140,.9,"-1.1s"),(sx+10,165,.7,"-2.2s"),(sx+190,62,.6,"-.6s"),(sx+100,205,1,"-1.7s")]
    sv = "".join(f'<g transform="translate({x:.0f} {y}) scale({s})"><path class="tw" style="animation-delay:{dl}" d="{star}" fill="{pink}"/></g>' for x,y,s,dl in stars)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 250" width="1200" height="250" role="img" aria-label="I'm just a girl. living in an AI world"><style>{"".join(css)}</style>
<path class="l1" fill="{fg}" d="{d1}"/>{chars}
<g class="cur" style="transform:translateX({N*CW:.1f}px)"><rect class="blink" x="{X0+2}" y="{Y2-MS*0.82:.0f}" width="4" height="{MS*1.05:.0f}" rx="1.5" fill="{pink}"/></g>{sv}</svg>'''

V = {"hero": {"font":"Supreme-Bold.otf","size":104,"track":-3}}
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
LIGHT = ("#1b1b1f","#3d3d45","#e8458b"); DARK = ("#f4f1f2","#c9c4c8","#ff6fae")
for k, v in V.items():
    open(f"{out}/{k}-light.svg","w").write(build(v, LIGHT)); open(f"{out}/{k}-dark.svg","w").write(build(v, DARK))
