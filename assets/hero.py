import sys
out = sys.argv[1]
L1 = "I'm just a girl."
L2 = "living in an AI world"
N = len(L2); CW = 24; X0 = 84; Y2 = 186
type_start, per_char = 10.0, 1.3      # % of a 10s loop
erase_start, per_erase = 80.0, 0.6
appear = [type_start + i*per_char for i in range(N)]
vanish = [erase_start + (N-1-i)*per_erase for i in range(N)]
e = 0.01

def build(fg, muted, pink):
    css = [f".l1{{font:italic 400 68px ui-serif,'New York',Georgia,'Times New Roman',serif;fill:{fg};letter-spacing:-1px;animation:in 10s ease-out infinite}}",
           "@keyframes in{0%{opacity:0;transform:translateY(6px)}6%,94%{opacity:1;transform:none}100%{opacity:0}}",
           f".m{{font:500 40px ui-monospace,'SF Mono',Menlo,Consolas,monospace;fill:{muted}}}",
           f".ai{{fill:{pink};font-weight:700}}",
           ".cur{animation:cur 10s step-end infinite}",
           ".blink{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}",
           ".tw{transform-box:fill-box;transform-origin:center;animation:tw 3.2s ease-in-out infinite}",
           "@keyframes tw{0%,100%{opacity:.15;transform:scale(.6) rotate(0)}50%{opacity:1;transform:scale(1) rotate(45deg)}}"]
    for i in range(N):
        a, v = appear[i], vanish[i]
        css.append(f".c{i}{{animation:c{i} 10s linear infinite}}@keyframes c{i}{{0%,{a-e:.2f}%{{opacity:0}}{a:.2f}%,{v:.2f}%{{opacity:1}}{v+e:.2f}%,100%{{opacity:0}}}}")
    # cursor position: chars visible at each event
    events = sorted([(a, 1) for a in appear] + [(v, -1) for v in vanish])
    kf, n = ["0%{transform:translateX(0)}"], 0
    for t, d in events:
        n += d
        kf.append(f"{t:.2f}%{{transform:translateX({n*CW}px)}}")
    kf.append("100%{transform:translateX(0)}")
    css.append("@keyframes cur{" + "".join(kf) + "}")
    css.append("@media (prefers-reduced-motion: reduce){*{animation:none!important}}")
    chars = []
    for i, ch in enumerate(L2):
        cls = "m ai" if 13 <= i <= 14 else "m"
        if ch == " ": continue
        chars.append(f'<text class="{cls} c{i}" x="{X0 + i*CW + CW/2}" y="{Y2}" text-anchor="middle">{ch}</text>')
    star = "M0,-11 C1.5,-2 2,-1.5 11,0 C2,1.5 1.5,2 0,11 C-1.5,2 -2,1.5 -11,0 C-2,-1.5 -1.5,-2 0,-11Z"
    stars = [(980,78,1.4,"0s"),(1062,140,0.9,"-1.1s"),(918,170,0.7,"-2.2s"),(1110,62,0.6,"-0.6s"),(1020,200,1.0,"-1.7s")]
    sv = "".join(f'<g transform="translate({x} {y}) scale({s})"><path class="tw" style="animation-delay:{d}" d="{star}" fill="{pink}"/></g>' for x,y,s,d in stars)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 250" width="1200" height="250" role="img" aria-label="I'm just a girl. living in an AI world">
<style>{"".join(css)}</style>
<text class="l1" x="{X0-4}" y="112">I’m just a girl.</text>
{"".join(chars)}
<g class="cur" style="transform:translateX({N*CW}px)"><rect class="blink" x="{X0+2}" y="{Y2-34}" width="3" height="42" rx="1.5" fill="{pink}"/></g>
{sv}
</svg>'''

open(f"{out}/hero-light.svg","w").write(build("#1b1b1f","#3d3d45","#e8458b"))
open(f"{out}/hero-dark.svg","w").write(build("#f4f1f2","#c9c4c8","#ff6fae"))
