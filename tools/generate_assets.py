#!/usr/bin/env python3
"""Generates the animated SVG design system for the Nirmana-KAS profile README."""
import math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)

# ---------- design tokens ----------
BG, PANEL, PANEL2, BORDER = "#0d1117", "#161b22", "#010409", "#30363d"
TEXT, MUTED, DIM = "#e6edf3", "#8b949e", "#484f58"
CYAN, VIOLET, GREEN, AMBER, RED, BLUE, PINK = "#22d3ee", "#a78bfa", "#3fb950", "#f0b429", "#f85149", "#58a6ff", "#f778ba"
MONO = "'JetBrains Mono','Cascadia Code','SF Mono',Consolas,'Liberation Mono',Menlo,monospace"
SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"

BASE_CSS = f"""
.m{{font-family:{MONO}}} .s{{font-family:{SANS}}}
.t{{fill:{TEXT}}} .mu{{fill:{MUTED}}} .di{{fill:{DIM}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
.blink{{animation:blink 1.1s steps(1) infinite}}
@keyframes fadeUp{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
@keyframes fadeIn{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
.pulse{{animation:pulse 2.4s ease-in-out infinite}}
"""

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def svg(w, h, body, css="", label=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}">\n<style>{BASE_CSS}{css}</style>\n{body}\n</svg>\n')

def defs_common():
    return f'''<defs>
<linearGradient id="brand" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{VIOLET}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#21262d"/></pattern>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="softglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter>
</defs>'''

def window(w, h, title, tabs=None, right=""):
    """Editor-style window frame shared by every panel."""
    o = [f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>',
         f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="12" fill="url(#dots)" opacity=".55"/>',
         f'<path d="M1 37V13A12 12 0 0 1 13 1H{w-13}A12 12 0 0 1 {w-1} 13V37Z" fill="{PANEL}"/>',
         f'<line x1="1" y1="37.5" x2="{w-1}" y2="37.5" stroke="{BORDER}"/>']
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        o.append(f'<circle cx="{22+i*20}" cy="19" r="6" fill="{c}"/>')
    x = 96
    if tabs:
        for i, t in enumerate(tabs):
            tw = len(t) * 7.4 + 34
            if i == 0:
                o.append(f'<rect x="{x}" y="6" width="{tw}" height="32" rx="6" fill="{BG}"/>'
                         f'<rect x="{x}" y="6" width="{tw}" height="2" rx="1" fill="url(#brand)"/>')
            col = TEXT if i == 0 else MUTED
            o.append(f'<circle cx="{x+14}" cy="22" r="3.5" fill="{[CYAN,VIOLET,AMBER,GREEN,PINK][i%5]}"/>'
                     f'<text x="{x+24}" y="26" class="m" font-size="12" fill="{col}">{esc(t)}</text>')
            x += tw + 4
    else:
        o.append(f'<text x="{w/2}" y="24" text-anchor="middle" class="m mu" font-size="12">{esc(title)}</text>')
    if right:
        o.append(f'<text x="{w-18}" y="24" text-anchor="end" class="m di" font-size="12">{esc(right)}</text>')
    return "\n".join(o)

def kf(name, points):
    """points: list of (percent, css)"""
    return "@keyframes %s{%s}" % (name, "".join("%.2f%%{%s}" % (p, c) for p, c in points))

# =====================================================================
# 1. HERO
# =====================================================================
def hero():
    W, H = 1000, 440
    css = []
    b = [defs_common(), f'''<defs>
<radialGradient id="hv" cx="0.8" cy="0.3" r="0.5"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".22"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<radialGradient id="hc" cx="0.15" cy="0.95" r="0.5"><stop offset="0" stop-color="{CYAN}" stop-opacity=".14"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<radialGradient id="sphere" cx="0.38" cy="0.32" r="0.75"><stop offset="0" stop-color="#1c2541"/><stop offset=".7" stop-color="#0b1120"/><stop offset="1" stop-color="#05080f"/></radialGradient>
<linearGradient id="shim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="ul"><rect x="48" y="164" width="96" height="3" rx="1.5"/></clipPath>
</defs>''']
    b.append(window(W, H, "", tabs=["profile.ts", "agents.py", "infra.yaml", "SECURITY.md"], right="shehan@nirmana-kas: ~"))
    b.append(f'<rect x="1" y="38" width="{W-2}" height="{H-66}" fill="url(#hv)"/><rect x="1" y="38" width="{W-2}" height="{H-66}" fill="url(#hc)"/>')

    # --- left column
    css.append(".h1{animation:fadeUp .7s ease-out both}")
    b.append(f'<g class="h1" style="animation-delay:.05s"><text x="48" y="90" class="m" font-size="12.5" fill="{CYAN}" letter-spacing="3">SOFTWARE ENGINEER  /  SRI LANKA</text></g>')
    b.append(f'<g class="h1" style="animation-delay:.15s"><text x="46" y="148" class="s t" font-size="58" font-weight="800" letter-spacing="-1.5">Shehan Nirmana</text></g>')
    b.append(f'<rect x="48" y="164" width="96" height="3" rx="1.5" fill="url(#brand)"/>'
             f'<g clip-path="url(#ul)"><rect x="0" y="164" width="40" height="3" fill="url(#shim)">'
             f'<animate attributeName="x" values="8;150" dur="2.6s" repeatCount="indefinite"/></rect></g>')
    b.append(f'<g class="h1" style="animation-delay:.3s"><text x="48" y="198" class="s mu" font-size="17">'
             f'Full Stack <tspan fill="{DIM}">·</tspan> AI / ML <tspan fill="{DIM}">·</tspan> Agentic AI '
             f'<tspan fill="{DIM}">·</tspan> ERP <tspan fill="{DIM}">·</tspan> DevSecOps</text></g>')

    # terminal
    tx, ty, tw, th = 48, 222, 540, 166
    b.append(f'<g class="h1" style="animation-delay:.45s">'
             f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="9" fill="{PANEL2}" fill-opacity=".92" stroke="{BORDER}"/>'
             f'<text x="{tx+tw-14}" y="{ty+20}" text-anchor="end" class="m di" font-size="11">zsh</text></g>')
    fs = 13.5
    cmd = "shehan --init --profile"
    css.append(f".type{{clip-path:inset(0 100% 0 0);animation:typ 1.1s steps({len(cmd)}) 1s forwards}}"
               "@keyframes typ{to{clip-path:inset(0 0 0 0)}}")
    y0 = ty + 32
    b.append(f'<text x="{tx+18}" y="{y0}" class="m" font-size="{fs}"><tspan fill="{GREEN}">❯</tspan> '
             f'<tspan fill="{CYAN}">~</tspan></text>'
             f'<text x="{tx+50}" y="{y0}" class="m t type" font-size="{fs}">{cmd}</text>')
    rows = [("degree", "BSc (Hons) Computer Science · NSBM · Second Upper"),
            ("focus", "agentic-ai · ml · full-stack · erp · devsecops"),
            ("langs", "python · typescript · dart · c# · java · php · sql"),
            ("status", "open to work · freelance · remote-ready")]
    for i, (k, v) in enumerate(rows):
        y = y0 + 25 * (i + 1)
        b.append(f'<g style="animation:fadeIn .25s ease-out {2.3+i*0.22:.2f}s both">'
                 f'<text x="{tx+18}" y="{y}" class="m" font-size="{fs}"><tspan fill="{GREEN}">✓</tspan> '
                 f'<tspan fill="{VIOLET}">{k:<7}</tspan><tspan fill="{TEXT}" xml:space="preserve"> {esc(v)}</tspan></text></g>')
    yl = y0 + 25 * 5 + 2
    b.append(f'<g style="animation:fadeIn .2s {3.3:.2f}s both"><text x="{tx+18}" y="{yl}" class="m" font-size="{fs}">'
             f'<tspan fill="{GREEN}">❯</tspan> <tspan fill="{CYAN}">~</tspan> <tspan class="blink" fill="{TEXT}">▋</tspan></text></g>')

    # --- right: rotating wireframe globe
    cx, cy, r = 790, 220, 118
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r+30}" fill="{VIOLET}" opacity=".10" filter="url(#softglow)"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sphere)" stroke="{CYAN}" stroke-opacity=".55"/>')
    g = [f'<g fill="none" stroke="{CYAN}" stroke-width="1">']
    for lat in (-60, -40, -20, 0, 20, 40, 60):
        yy = cy - r * math.sin(math.radians(lat))
        rx = r * math.cos(math.radians(lat))
        g.append(f'<ellipse cx="{cx}" cy="{yy:.1f}" rx="{rx:.1f}" ry="{rx*0.16:.1f}" stroke-opacity=".22"/>')
    N, steps, dur = 8, 48, 14
    for k in range(N):
        vals, ops = [], []
        for s in range(steps + 1):
            a = 2 * math.pi * s / steps + k * math.pi / N
            vals.append(f"{abs(r*math.sin(a)):.1f}")
            ops.append(f"{0.12 + 0.38*max(0, math.cos(a)):.2f}")
        g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{vals[0]}" ry="{r}" stroke-opacity="{ops[0]}">'
                 f'<animate attributeName="rx" values="{";".join(vals)}" dur="{dur}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="stroke-opacity" values="{";".join(ops)}" dur="{dur}s" repeatCount="indefinite"/></ellipse>')
    g.append('</g>')
    b += g
    # arcs between "regions" on the globe
    arcs = [((cx-70, cy-30), (cx+40, cy-70), (cx-10, cy-120)), ((cx+40, cy-70), (cx+75, cy+35), (cx+110, cy-30)),
            ((cx-60, cy+50), (cx+75, cy+35), (cx+5, cy+105))]
    for i, (p1, p2, c) in enumerate(arcs):
        d = f"M{p1[0]} {p1[1]}Q{c[0]} {c[1]} {p2[0]} {p2[1]}"
        b.append(f'<path d="{d}" fill="none" stroke="{VIOLET}" stroke-width="1.5" stroke-dasharray="4 5" opacity=".8">'
                 f'<animate attributeName="stroke-dashoffset" values="36;0" dur="1.6s" repeatCount="indefinite"/></path>'
                 f'<circle r="2.6" fill="#fff" filter="url(#glow)"><animateMotion dur="{2.4+i*0.5}s" begin="-{i*0.7}s" repeatCount="indefinite" path="{d}"/></circle>')
    for i, (x, y) in enumerate([(cx-70, cy-30), (cx+40, cy-70), (cx+75, cy+35), (cx-60, cy+50)]):
        b.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{CYAN}" filter="url(#glow)"/>'
                 f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="{CYAN}"><animate attributeName="r" values="4;14" dur="2.4s" begin="-{i*0.6}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="stroke-opacity" values=".8;0" dur="2.4s" begin="-{i*0.6}s" repeatCount="indefinite"/></circle>')

    # orbits with labelled chips
    def orbit(rx, ry, rot, n=96):
        pts = []
        for i in range(n + 1):
            a = 2 * math.pi * i / n
            x, y = rx * math.cos(a), ry * math.sin(a)
            c, s_ = math.cos(math.radians(rot)), math.sin(math.radians(rot))
            pts.append((cx + x*c - y*s_, cy + x*s_ + y*c))
        return "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    o1, o2 = orbit(172, 46, -14), orbit(150, 62, 22)
    b.append(f'<path d="{o1}" fill="none" stroke="{CYAN}" stroke-opacity=".35" stroke-dasharray="2 6"/>')
    b.append(f'<path d="{o2}" fill="none" stroke="{VIOLET}" stroke-opacity=".35" stroke-dasharray="2 6"/>')
    chips = [("LLM", o1, CYAN, 0), ("RAG", o1, CYAN, 1/3), ("K8s", o1, CYAN, 2/3),
             ("ERP", o2, VIOLET, 0.15), ("API", o2, VIOLET, 0.48), ("SEC", o2, VIOLET, 0.81)]
    for label, path, col, off in chips:
        d = 20 if path is o1 else 24
        b.append(f'<g><rect x="-21" y="-11" width="42" height="22" rx="6" fill="{PANEL}" stroke="{col}" stroke-opacity=".8"/>'
                 f'<text y="4.5" text-anchor="middle" class="m" font-size="11.5" font-weight="700" fill="{col}">{label}</text>'
                 f'<animateMotion dur="{d}s" begin="-{off*d:.2f}s" repeatCount="indefinite" path="{path}"/></g>')

    # status bar
    sy = H - 28
    b.append(f'<path d="M1 {sy}H{W-1}V{H-13}A12 12 0 0 1 {W-13} {H-1}H13A12 12 0 0 1 1 {H-13}Z" fill="{PANEL}"/>'
             f'<line x1="1" y1="{sy-.5}" x2="{W-1}" y2="{sy-.5}" stroke="{BORDER}"/>'
             f'<path d="M1 {sy}H118V{H-1}H13A12 12 0 0 1 1 {H-13}Z" fill="{VIOLET}" fill-opacity=".9"/>'
             f'<text x="16" y="{sy+18}" class="m" font-size="12" fill="#0d1117" font-weight="700">⎇ main</text>'
             f'<text x="138" y="{sy+18}" class="m mu" font-size="12" xml:space="preserve">⟳ synced   <tspan fill="{GREEN}">✓</tspan> 0 problems   ⚡ CI passing</text>'
             f'<text x="{W-120}" y="{sy+18}" class="m mu" font-size="12" text-anchor="end" xml:space="preserve">UTF-8   LF   TypeScript   Ln 2026, Col 12</text>'
             f'<circle cx="{W-104}" cy="{sy+14}" r="4" fill="{GREEN}" class="pulse"/>'
             f'<text x="{W-94}" y="{sy+18}" class="m" font-size="12" fill="{GREEN}">online</text>')
    return svg(W, H, "\n".join(b), "".join(css), "Shehan Nirmana - Software Engineer: Full Stack, AI/ML, Agentic AI, ERP, DevSecOps")

# =====================================================================
# 2. SECTION HEADERS
# =====================================================================
def header(num, title, tag):
    W, H = 1000, 64
    css = (".ln{stroke-dasharray:1000;stroke-dashoffset:1000;animation:draw 1.4s cubic-bezier(.6,0,.2,1) .1s forwards}"
           "@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}")
    b = [defs_common(),
         f'<defs><linearGradient id="hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{VIOLET}"/><stop offset=".5" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>'
         f'<linearGradient id="sw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>',
         f'<text x="2" y="36" class="m" font-size="14" fill="{CYAN}" font-weight="700">{num}</text>',
         f'<text x="30" y="36" class="m di" font-size="14">//</text>',
         f'<text x="56" y="37" class="s t" font-size="24" font-weight="700" letter-spacing="-.3">{esc(title)}</text>',
         f'<text x="{W-2}" y="36" text-anchor="end" class="m mu" font-size="12.5"><tspan fill="{DIM}">[ </tspan>{esc(tag)}<tspan fill="{DIM}"> ]</tspan></text>',
         f'<rect x="0" y="55.5" width="{W}" height="1.5" fill="url(#hl)" style="transform-origin:0 0;animation:grow 1.4s cubic-bezier(.6,0,.2,1) .1s both"/>',
         f'<rect y="55" width="90" height="3" fill="url(#sw)" opacity=".8"><animate attributeName="x" values="-90;{W}" dur="5s" begin="1.5s" repeatCount="indefinite"/></rect>']
    return svg(W, H, "\n".join(b), css, f"{num} {title}")

# =====================================================================
# 3. NEOFETCH ABOUT
# =====================================================================
def about():
    W, H = 1000, 420
    css = []
    b = [defs_common(),
         f'<defs><linearGradient id="ag" x1="46" y1="104" x2="260" y2="240" gradientUnits="userSpaceOnUse">'
         f'<stop offset="0" stop-color="{VIOLET}"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{CYAN}"/>'
         f'<animateTransform attributeName="gradientTransform" type="rotate" values="0 153 172;360 153 172" dur="10s" repeatCount="indefinite"/></linearGradient></defs>',
         window(W, H, "shehan@nirmana-kas — neofetch", right="zsh — 120×32")]
    b.append(f'<text x="30" y="70" class="m" font-size="13.5"><tspan fill="{GREEN}">❯</tspan> <tspan fill="{TEXT}">neofetch</tspan></text>')
    font = {"S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
            "N": ["10001", "11001", "11001", "10101", "10011", "10011", "10001"]}
    cell, gap, ox, oy = 16, 3, 46, 104
    px_ = []
    for li, ch in enumerate("SN"):
        for r_, row in enumerate(font[ch]):
            for c_, v in enumerate(row):
                if v == "1":
                    px_.append((ox + (li * 6 + c_) * (cell + gap), oy + r_ * (cell + gap)))
    b.append(f'<g style="animation:fadeIn .8s .2s both">')
    for x, y in px_:
        b.append(f'<rect x="{x+4}" y="{y+4}" width="{cell}" height="{cell}" rx="2" fill="none" stroke="{VIOLET}" stroke-opacity=".35"/>')
    for i, (x, y) in enumerate(px_):
        b.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2.5" fill="url(#ag)">'
                 f'<animate attributeName="opacity" values="1;.55;1" dur="3s" begin="-{(x+y)/300:.2f}s" repeatCount="indefinite"/></rect>')
    b.append('</g>')
    b.append(f'<text x="44" y="300" class="m di" font-size="12" style="animation:fadeIn .6s .6s both">[ nirmana-kas ]</text>')
    b.append(f'<text x="44" y="330" class="m mu" font-size="12" style="animation:fadeIn .6s .8s both">"Every time, I try</text>'
             f'<text x="44" y="348" class="m mu" font-size="12" style="animation:fadeIn .6s .8s both"> to do my best."</text>')

    X = 330
    b.append(f'<g style="animation:fadeIn .3s .3s both"><text x="{X}" y="72" class="m" font-size="14.5" font-weight="700">'
             f'<tspan fill="{CYAN}">shehan</tspan><tspan fill="{TEXT}">@</tspan><tspan fill="{VIOLET}">nirmana-kas</tspan></text>'
             f'<text x="{X}" y="88" class="m di" font-size="13">──────────────────────────</text></g>')
    rows = [("Name", "Shehan Nirmana"),
            ("Role", "Full Stack Developer · AI/ML Engineer · Freelancer"),
            ("Degree", "BSc (Hons) Computer Science — NSBM Green University"),
            ("Class", "Second Class Upper Division"),
            ("Languages", "Python · TypeScript · JavaScript · Dart · C# · Java · PHP · SQL"),
            ("Frameworks", "Next.js · React · Flutter · FastAPI · ASP.NET Core · Flask"),
            ("AI / ML", "TensorFlow · EfficientNet · Grad-CAM · CV · LLM agents"),
            ("ERP", "Odoo 19 — data migration, BOM routing, 10+ ERP tools"),
            ("DevSecOps", "Docker · Vercel · AWS S3 · Supabase RLS · passkeys · 2FA"),
            ("Location", "Sri Lanka (UTC+05:30)"),
            ("Uptime", "always learning")]
    for i, (k, v) in enumerate(rows):
        y = 114 + i * 23
        b.append(f'<g style="animation:fadeIn .25s {0.5+i*0.12:.2f}s both"><text x="{X}" y="{y}" class="m" font-size="13.5">'
                 f'<tspan fill="{CYAN}" font-weight="700">{k}</tspan><tspan fill="{DIM}">: </tspan></text>'
                 f'<text x="{X+116}" y="{y}" class="m t" font-size="13">{esc(v)}</text></g>')
    yb = 114 + len(rows) * 23 + 6
    cols = ["#0d1117", RED, GREEN, AMBER, BLUE, VIOLET, CYAN, TEXT]
    for i, c in enumerate(cols):
        b.append(f'<rect x="{X+i*30}" y="{yb}" width="30" height="16" fill="{c}" stroke="{BORDER}" stroke-width=".5" style="animation:fadeIn .2s {1.9+i*0.05:.2f}s both"/>')
    return svg(W, H, "\n".join(b), "".join(css), "neofetch-style profile of Shehan Nirmana")

# =====================================================================
# 4. ARCHITECTURE
# =====================================================================
def box(x, y, w, h, title, sub, accent=CYAN, hl=False, delay=0.0):
    fill = "#1a1530" if hl else PANEL
    stroke = VIOLET if hl else BORDER
    o = [f'<g style="animation:fadeUp .5s ease-out {delay:.2f}s both">',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}"/>',
         f'<rect x="{x}" y="{y+10}" width="3" height="{h-20}" rx="1.5" fill="{accent}"/>']
    if hl:
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{VIOLET}" stroke-width="2" class="pulse"/>')
    if sub:
        o.append(f'<text x="{x+w/2+1}" y="{y+h/2-3}" text-anchor="middle" class="s t" font-size="13.5" font-weight="700">{esc(title)}</text>'
                 f'<text x="{x+w/2+1}" y="{y+h/2+14}" text-anchor="middle" class="m mu" font-size="11">{esc(sub)}</text>')
    else:
        o.append(f'<text x="{x+w/2+1}" y="{y+h/2+5}" text-anchor="middle" class="s t" font-size="13.5" font-weight="700">{esc(title)}</text>')
    o.append('</g>')
    return "".join(o)

def packet(d, col, dur, off):
    return (f'<circle r="3" fill="{col}" filter="url(#glow)"><animateMotion dur="{dur}s" begin="-{off:.2f}s" '
            f'repeatCount="indefinite" path="{d}"/></circle>')

def architecture():
    W, H = 1000, 560
    b = [defs_common(), window(W, H, "system-architecture.drawio — what i build", right="v2026.12")]
    labels = [("CLIENT", 97), ("EDGE", 202), ("SERVICES", 321), ("DATA", 434)]
    for t, y in labels:
        b.append(f'<text x="34" y="{y}" class="m di" font-size="11" letter-spacing="2.5">{t}</text>')
    # zero-trust perimeter
    b.append(f'<rect x="124" y="150" width="612" height="370" rx="12" fill="{RED}" fill-opacity=".025" stroke="{AMBER}" stroke-opacity=".7" stroke-dasharray="6 5">'
             f'<animate attributeName="stroke-dashoffset" values="0;-22" dur="1.4s" repeatCount="indefinite"/></rect>'
             f'<rect x="330" y="511" width="200" height="18" rx="4" fill="{BG}"/>'
             f'<text x="430" y="524" text-anchor="middle" class="m" font-size="11" fill="{AMBER}" letter-spacing="1.5">ZERO-TRUST BOUNDARY</text>')
    # connectors (drawn before boxes so packets pass "through")
    C = f'fill="none" stroke="{BORDER}" stroke-width="1.5"'
    l1 = [225, 430, 635]
    paths_down = []
    for x in l1:
        d = f"M{x} 124V150H430V175" if x != 430 else "M430 124V175"
        b.append(f'<path d="{d}" {C}/>')
        paths_down.append(d)
    b.append(f'<path d="M310 202H345M515 202H550" {C}/>')
    l3 = [208.5, 355.5, 502.5, 649.5]
    b.append(f'<path d="M430 229V260M208.5 260H649.5" {C}/>')
    for x in l3:
        b.append(f'<path d="M{x} 260V290" {C}/>')
    b.append(f'<path d="M140 386H720" {C}/>')
    for x in l3:
        b.append(f'<path d="M{x} 352V386" {C}/>')
    l4 = [192, 311, 430, 549, 668]
    for x in l4:
        b.append(f'<path d="M{x} 386V412" {C}/>')
    # packets
    for i, x in enumerate(l1):
        for j, x3 in enumerate([l3[i], l3[(i+1) % 4]]):
            start = f"M{x} 124V150H430V175" if x != 430 else "M430 124V175"
            d = f"{start}V260H{x3}V386H{l4[(i+j*2) % 5]}V412"
            b.append(packet(d, CYAN, 4.5 + i * .4 + j * .7, i * 1.3 + j * 2.1))
    for i, x3 in enumerate(l3):
        d = f"M{l4[(i+1) % 5]} 412V386H{x3}V260H430V175"
        b.append(packet(d, VIOLET, 5.2 + i * .3, i * 1.1))
    # boxes
    b.append(box(140, 70, 170, 54, "Web Apps", "Next.js · React · TS", CYAN, delay=.1))
    b.append(box(345, 70, 170, 54, "Mobile Apps", "Flutter · Dart", CYAN, delay=.15))
    b.append(box(550, 70, 170, 54, "ERP Portal", "Odoo 19 · OWL", CYAN, delay=.2))
    b.append(box(140, 175, 170, 54, "Abuse Protection", "rate limit · lockout", AMBER, delay=.3))
    b.append(box(345, 175, 170, 54, "API Layer", "REST · Next.js routes", AMBER, delay=.35))
    b.append(box(550, 175, 170, 54, "Identity & Access", "passkey · 2FA · JWT", AMBER, delay=.4))
    svcs = [("API Services", "FastAPI · ASP.NET", BLUE, False), ("Agent Runtime", "LLM · RAG · tools", VIOLET, True),
            ("ERP Modules", "Odoo · Python", PINK, False), ("ML Inference", "TF · Grad-CAM", GREEN, False)]
    for i, (t, s, c, hl) in enumerate(svcs):
        b.append(box(140 + i * 147, 290, 137, 62, t, s, c, hl, delay=.5 + i * .05))
    dbs = [("PostgreSQL", "Supabase · RLS"), ("MongoDB", "Atlas"), ("SQL Server", "T-SQL"), ("Firebase", "realtime"), ("AWS S3", "objects")]
    for i, (t, s) in enumerate(dbs):
        b.append(box(140 + i * 119, 412, 104, 50, t, s, GREEN, delay=.7 + i * .05))
    # legend
    b.append(f'<g class="m mu" font-size="11"><circle cx="150" cy="494" r="3.5" fill="{CYAN}"/><text x="160" y="498">request</text>'
             f'<circle cx="230" cy="494" r="3.5" fill="{VIOLET}"/><text x="240" y="498">response / event</text>'
             f'<text x="720" y="498" text-anchor="end" fill="{DIM}">encrypted in transit · row-level security · audited</text></g>')

    # ops panel
    px, py, pw, ph = 760, 60, 216, 460
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL2}" stroke="{BORDER}"/>'
             f'<text x="{px+16}" y="{py+26}" class="m" font-size="11" fill="{CYAN}" letter-spacing="2">PLATFORM / OPS</text>'
             f'<line x1="{px+16}" y1="{py+38}" x2="{px+pw-16}" y2="{py+38}" stroke="{BORDER}"/>')
    ops = [("GitHub Actions", "CI/CD workflows"), ("Docker", "containerised services"), ("Vercel", "190+ production deploys"),
           ("AWS S3 · Cloudinary", "object + media storage"), ("Turborepo · pnpm", "monorepo builds"), ("Playwright · Vitest", "e2e + unit tests"),
           ("Prisma · Supabase", "schema + migrations"), ("Security Monitor", "audit logs · alerts")]
    for i, (t, s) in enumerate(ops):
        y = py + 66 + i * 48
        b.append(f'<g style="animation:fadeIn .3s {0.4+i*0.1:.2f}s both">'
                 f'<rect x="{px+12}" y="{y-18}" width="{pw-24}" height="40" rx="6" fill="{PANEL}" stroke="{BORDER}" stroke-opacity=".6"/>'
                 f'<text x="{px+24}" y="{y}" class="s t" font-size="13" font-weight="700">{esc(t)}</text>'
                 f'<text x="{px+24}" y="{y+15}" class="m mu" font-size="10.5">{esc(s)}</text>'
                 f'<circle cx="{px+pw-26}" cy="{y+2}" r="4" fill="{GREEN}" class="pulse" style="animation-delay:-{i*0.3:.1f}s"/></g>')
    d = f"M{px} 290H737"
    b.append(f'<path d="{d}" fill="none" stroke="{GREEN}" stroke-opacity=".6" stroke-dasharray="4 4"><animate attributeName="stroke-dashoffset" values="16;0" dur=".8s" repeatCount="indefinite"/></path>'
             f'<path d="M742 286L736 290L742 294" fill="none" stroke="{GREEN}" stroke-width="1.5"/>')
    return svg(W, H, "\n".join(b), "", "System architecture: clients, zero-trust edge, services, agent runtime, ERP, ML, data stores and platform ops")

# =====================================================================
# 5. AGENTS
# =====================================================================
def agents():
    W, H = 1000, 440
    css = []
    b = [defs_common(), window(W, H, "", tabs=["orchestrator.py", "agent.trace"], right="python 3.12")]
    cx, cy = 270, 245
    nodes = [("Planner", "task decomposition", (270, 108), VIOLET),
             ("Memory", "short + long term", (436, 178), BLUE),
             ("Retriever", "RAG · vector search", (436, 312), CYAN),
             ("Tool Router", "APIs · SQL · web", (270, 382), GREEN),
             ("Code Exec", "sandboxed runtime", (104, 312), AMBER),
             ("Critic", "eval · guardrails", (104, 178), PINK)]
    for i, (_, _, (x, y), col) in enumerate(nodes):
        d = f"M{cx} {cy}L{x} {y}"
        b.append(f'<path d="{d}" stroke="{BORDER}" stroke-width="1.5"/>'
                 f'<path d="{d}" stroke="{col}" stroke-opacity=".7" stroke-width="1.5" stroke-dasharray="3 7">'
                 f'<animate attributeName="stroke-dashoffset" values="20;0" dur="1s" repeatCount="indefinite"/></path>'
                 f'<circle r="3.5" fill="{col}" filter="url(#glow)"><animateMotion dur="2.8s" begin="-{i*0.47:.2f}s" repeatCount="indefinite" '
                 f'keyPoints="0;1;0" keyTimes="0;.5;1" calcMode="linear" path="{d}"/></circle>')
    # orchestrator core
    def hexp(r):
        return "M" + "L".join(f"{cx + r*math.cos(math.radians(60*k-90)):.1f} {cy + r*math.sin(math.radians(60*k-90)):.1f}" for k in range(6)) + "Z"
    b.append(f'<circle cx="{cx}" cy="{cy}" r="96" fill="{VIOLET}" opacity=".12" filter="url(#softglow)"/>')
    b.append(f'<g><circle cx="{cx}" cy="{cy}" r="96" fill="none" stroke="{VIOLET}" stroke-opacity=".5" stroke-dasharray="1 7" stroke-linecap="round" stroke-width="2"/>'
             f'<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="24s" repeatCount="indefinite"/></g>')
    b.append(f'<g><path d="{hexp(84)}" fill="none" stroke="{CYAN}" stroke-opacity=".3" stroke-dasharray="30 12"/>'
             f'<animateTransform attributeName="transform" type="rotate" values="360 {cx} {cy};0 {cx} {cy}" dur="18s" repeatCount="indefinite"/></g>')
    b.append(f'<path d="{hexp(66)}" fill="#151030" stroke="url(#brand)" stroke-width="2"/>')
    b.append(f'<text x="{cx}" y="{cy-6}" text-anchor="middle" class="m" font-size="9.5" fill="{CYAN}" letter-spacing="1.2">ORCHESTRATOR</text>'
             f'<text x="{cx}" y="{cy+12}" text-anchor="middle" class="s t" font-size="13" font-weight="700">LLM Agent</text>'
             f'<text x="{cx}" y="{cy+28}" text-anchor="middle" class="m mu" font-size="10">goal→plan→act</text>')
    for t, s, (x, y), col in nodes:
        b.append(f'<rect x="{x-66}" y="{y-23}" width="132" height="46" rx="8" fill="{PANEL}" stroke="{col}" stroke-opacity=".75"/>'
                 f'<text x="{x}" y="{y-3}" text-anchor="middle" class="s t" font-size="13" font-weight="700">{t}</text>'
                 f'<text x="{x}" y="{y+13}" text-anchor="middle" class="m mu" font-size="10">{s}</text>')

    # trace panel
    px, py, pw, ph = 540, 58, 436, 362
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL2}" stroke="{BORDER}"/>'
             f'<text x="{px+16}" y="{py+25}" class="m" font-size="11" fill="{CYAN}" letter-spacing="2">AGENT.TRACE</text>'
             f'<text x="{px+pw-16}" y="{py+25}" text-anchor="end" class="m di" font-size="11">run #a7f3 · streaming</text>'
             f'<circle cx="{px+pw-170}" cy="{py+21}" r="3.5" fill="{RED}" class="pulse"/>'
             f'<line x1="{px+16}" y1="{py+38}" x2="{px+pw-16}" y2="{py+38}" stroke="{BORDER}"/>')
    trace = [("00.00", "goal", "build monthly sales insight report", TEXT),
             ("00.12", "planner", "decomposed into 4 subtasks", VIOLET),
             ("00.47", "memory", "recalled 3 similar past runs", BLUE),
             ("01.05", "rag", "retrieved 12 chunks · reranked", CYAN),
             ("01.88", "tool", "sql.query(sales, month=2026-11)", GREEN),
             ("02.41", "code", "pandas → 6 charts rendered", AMBER),
             ("03.06", "critic", "factuality 0.94 → pass", PINK),
             ("03.20", "output", "report.pdf delivered ✓", GREEN)]
    D = 14.0
    for i, (ts, tag, msg, col) in enumerate(trace):
        y = py + 66 + i * 34
        t0 = (0.6 + i * 1.05) / D * 100
        css.append(kf(f"tr{i}", [(0, "opacity:0"), (t0, "opacity:0;transform:translateX(-6px)"), (t0 + 2.5, "opacity:1;transform:none"),
                                 (92, "opacity:1"), (97, "opacity:0"), (100, "opacity:0")]))
        b.append(f'<g style="animation:tr{i} {D}s linear infinite"><text x="{px+16}" y="{y}" class="m" font-size="12.5">'
                 f'<tspan fill="{DIM}">{ts}</tspan></text>'
                 f'<text x="{px+66}" y="{y}" class="m" font-size="12.5" font-weight="700" fill="{col}">{tag}</text>'
                 f'<text x="{px+136}" y="{y}" class="m t" font-size="12.5">{esc(msg)}</text></g>')
    t0 = (0.6 + 8 * 1.05) / D * 100
    css.append(kf("trd", [(0, "opacity:0"), (t0, "opacity:0"), (t0 + 2.5, "opacity:1"), (92, "opacity:1"), (97, "opacity:0"), (100, "opacity:0")]))
    b.append(f'<g style="animation:trd {D}s linear infinite">'
             f'<line x1="{px+16}" y1="{py+ph-42}" x2="{px+pw-16}" y2="{py+ph-42}" stroke="{BORDER}"/>'
             f'<text x="{px+16}" y="{py+ph-17}" class="m" font-size="12" fill="{GREEN}">✓ completed in 3.2s · 6 tool calls · 0 errors</text></g>')
    return svg(W, H, "\n".join(b), "".join(css), "Agentic AI orchestrator with planner, memory, retriever, tool router, code execution and critic, plus a live trace")

# =====================================================================
# 6. CI/CD PIPELINE
# =====================================================================
def pipeline():
    W, H = 1000, 300
    css = []
    b = [defs_common(), window(W, H, "", tabs=[".github/workflows/ci-cd.yml"], right="on: push · branch: main")]
    stages = [("Commit", "git push · PR"), ("Build", "pnpm · turbo"), ("Test", "Playwright · Vitest"),
              ("Scan", "lint · audit"), ("Package", "Docker · PyInstaller"), ("Deploy", "Vercel · S3"),
              ("Observe", "monitor · alerts")]
    D = 12.0
    n = len(stages)
    xs = [88 + i * (W - 176) / (n - 1) for i in range(n)]
    cy = 150
    pct = lambda t: t / D * 100
    S = [0.6 + i * 1.35 for i in range(n)]
    E = [s + 1.0 for s in S]
    # header status
    css.append(kf("run", [(0, "opacity:1"), (pct(E[-1]), "opacity:1"), (pct(E[-1]) + .5, "opacity:0"), (97, "opacity:0"), (100, "opacity:1")]))
    css.append(kf("ok", [(0, "opacity:0"), (pct(E[-1]), "opacity:0"), (pct(E[-1]) + .5, "opacity:1"), (95, "opacity:1"), (97, "opacity:0"), (100, "opacity:0")]))
    b.append(f'<text x="28" y="76" class="m mu" font-size="12" xml:space="preserve">workflow <tspan fill="{TEXT}">ci-cd</tspan>   trigger <tspan fill="{TEXT}">push</tspan>   runner <tspan fill="{TEXT}">ubuntu-latest</tspan></text>')
    b.append(f'<g style="animation:run {D}s linear infinite"><rect x="{W-150}" y="60" width="124" height="24" rx="12" fill="{AMBER}" fill-opacity=".12" stroke="{AMBER}" stroke-opacity=".6"/>'
             f'<circle cx="{W-134}" cy="72" r="4" fill="{AMBER}" class="pulse"/><text x="{W-122}" y="76" class="m" font-size="12" fill="{AMBER}">running…</text></g>'
             f'<g style="animation:ok {D}s linear infinite"><rect x="{W-150}" y="60" width="124" height="24" rx="12" fill="{GREEN}" fill-opacity=".14" stroke="{GREEN}" stroke-opacity=".7"/>'
             f'<text x="{W-88}" y="76" text-anchor="middle" class="m" font-size="12" fill="{GREEN}">✓ passed</text></g>')
    for i in range(n - 1):
        x1, x2 = xs[i] + 28, xs[i + 1] - 28
        L = x2 - x1
        b.append(f'<line x1="{x1}" y1="{cy}" x2="{x2}" y2="{cy}" stroke="{BORDER}" stroke-width="2"/>')
        css.append(kf(f"c{i}", [(0, f"stroke-dashoffset:{L:.1f}"), (pct(E[i]), f"stroke-dashoffset:{L:.1f}"),
                                 (pct(S[i + 1]), "stroke-dashoffset:0"), (95, "stroke-dashoffset:0;opacity:1"), (98, "opacity:0"), (100, f"stroke-dashoffset:{L:.1f};opacity:0")]))
        b.append(f'<line x1="{x1}" y1="{cy}" x2="{x2}" y2="{cy}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="{L:.1f}" style="animation:c{i} {D}s linear infinite"/>')
    for i, (t, s) in enumerate(stages):
        x = xs[i]
        css.append(kf(f"r{i}", [(0, "opacity:0"), (pct(S[i]), "opacity:0"), (pct(S[i]) + .3, "opacity:1"), (pct(E[i]), "opacity:1"), (pct(E[i]) + .3, "opacity:0"), (100, "opacity:0")]))
        css.append(kf(f"d{i}", [(0, "opacity:0"), (pct(E[i]), "opacity:0"), (pct(E[i]) + .8, "opacity:1"), (95, "opacity:1"), (98, "opacity:0"), (100, "opacity:0")]))
        b.append(f'<circle cx="{x}" cy="{cy}" r="24" fill="{PANEL}" stroke="{BORDER}" stroke-width="2"/>'
                 f'<text x="{x}" y="{cy+5}" text-anchor="middle" class="m di" font-size="13" font-weight="700">{i+1:02d}</text>')
        b.append(f'<g style="animation:r{i} {D}s linear infinite"><circle cx="{x}" cy="{cy}" r="24" fill="{AMBER}" fill-opacity=".08"/>'
                 f'<g><circle cx="{x}" cy="{cy}" r="24" fill="none" stroke="{AMBER}" stroke-width="2.5" stroke-dasharray="38 113" stroke-linecap="round"/>'
                 f'<animateTransform attributeName="transform" type="rotate" values="0 {x} {cy};360 {x} {cy}" dur=".9s" repeatCount="indefinite"/></g>'
                 f'<text x="{x}" y="{cy+5}" text-anchor="middle" class="m" font-size="13" font-weight="700" fill="{AMBER}">{i+1:02d}</text></g>')
        b.append(f'<g style="animation:d{i} {D}s linear infinite"><circle cx="{x}" cy="{cy}" r="24" fill="#0f2a1a" stroke="{GREEN}" stroke-width="2"/>'
                 f'<path d="M{x-8} {cy}l5.5 5.5 11-11" fill="none" stroke="{GREEN}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>')
        b.append(f'<text x="{x}" y="{cy+52}" text-anchor="middle" class="s t" font-size="14" font-weight="700">{t}</text>'
                 f'<text x="{x}" y="{cy+70}" text-anchor="middle" class="m mu" font-size="10.5">{esc(s)}</text>')
    b.append(f'<line x1="24" y1="{H-46}" x2="{W-24}" y2="{H-46}" stroke="{BORDER}" stroke-dasharray="2 4"/>'
             f'<text x="{W/2}" y="{H-20}" text-anchor="middle" class="m mu" font-size="11.5">monorepo builds <tspan fill="{DIM}">·</tspan> preview deploys per PR '
             f'<tspan fill="{DIM}">·</tspan> shift-left security <tspan fill="{DIM}">·</tspan> zero-downtime releases <tspan fill="{DIM}">·</tspan> instant rollback</text>')
    return svg(W, H, "\n".join(b), "".join(css), "CI/CD pipeline: commit, build, test, security scan, package, deploy, observe")

# =====================================================================
# 7. SECURITY
# =====================================================================
def security():
    W, H = 1000, 400
    b = [defs_common(), window(W, H, "", tabs=["threat-monitor.log", "controls.yaml"], right="soc · live")]
    # log stream
    px, py, pw, ph = 22, 56, 378, 322
    b.append(f'<defs><clipPath id="lc"><rect x="{px}" y="{py+40}" width="{pw}" height="{ph-48}"/></clipPath>'
             f'<linearGradient id="fadeTB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{PANEL2}"/><stop offset=".12" stop-color="{PANEL2}" stop-opacity="0"/>'
             f'<stop offset=".88" stop-color="{PANEL2}" stop-opacity="0"/><stop offset="1" stop-color="{PANEL2}"/></linearGradient></defs>')
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL2}" stroke="{BORDER}"/>'
             f'<text x="{px+16}" y="{py+25}" class="m" font-size="11" fill="{CYAN}" letter-spacing="2">EVENT STREAM</text>'
             f'<circle cx="{px+pw-60}" cy="{py+21}" r="3.5" fill="{GREEN}" class="pulse"/><text x="{px+pw-16}" y="{py+25}" text-anchor="end" class="m" font-size="11" fill="{GREEN}">live</text>'
             f'<line x1="{px+16}" y1="{py+36}" x2="{px+pw-16}" y2="{py+36}" stroke="{BORDER}"/>')
    lv = {"BLOCK": RED, "ALLOW": GREEN, "ALERT": AMBER, "SCAN": CYAN, "PATCH": VIOLET}
    logs = [("12:04:11", "BLOCK", "sqli", "POST /api/login"), ("12:04:12", "ALLOW", "auth", "jwt verified · rbac ok"),
            ("12:04:14", "BLOCK", "xss", "GET /search?q=<script>"), ("12:04:17", "ALERT", "brute", "5 fails → rate-limited"),
            ("12:04:19", "ALLOW", "tls", "1.3 handshake · hsts"), ("12:04:22", "SCAN", "deps", "0 critical CVEs"),
            ("12:04:25", "BLOCK", "ssrf", "url → 169.254.x.x"), ("12:04:27", "ALLOW", "mfa", "totp challenge passed"),
            ("12:04:30", "PATCH", "image", "base → digest pinned"), ("12:04:33", "BLOCK", "idor", "GET /orders/1042"),
            ("12:04:36", "SCAN", "deps", "npm audit · 0 high"), ("12:04:38", "ALERT", "anom", "geo-velocity flagged")]
    step = 24
    blockH = len(logs) * step
    g = [f'<g clip-path="url(#lc)"><g>']
    for rep in range(2):
        for i, (t, l, k, m) in enumerate(logs):
            y = py + 62 + rep * blockH + i * step
            g.append(f'<text x="{px+16}" y="{y}" class="m" font-size="11.5"><tspan fill="{DIM}">{t}</tspan>'
                     f'<tspan x="{px+86}" fill="{lv[l]}" font-weight="700">{l}</tspan>'
                     f'<tspan x="{px+138}" fill="{MUTED}">{k}</tspan>'
                     f'<tspan x="{px+186}" fill="{TEXT}">{esc(m)}</tspan></text>')
    g.append(f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -{blockH}" dur="20s" repeatCount="indefinite"/></g></g>')
    b += g
    b.append(f'<rect x="{px+1}" y="{py+37}" width="{pw-2}" height="{ph-38}" fill="url(#fadeTB)"/>')

    # shield
    cx, cy = 508, 206
    def hexp(r):
        return "M" + "L".join(f"{cx + r*math.cos(math.radians(60*k-90)):.1f} {cy + r*math.sin(math.radians(60*k-90)):.1f}" for k in range(6)) + "Z"
    b.append(f'<circle cx="{cx}" cy="{cy}" r="70" fill="{CYAN}" opacity=".10" filter="url(#softglow)"/>')
    for i in range(2):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="64" fill="none" stroke="{CYAN}" stroke-width="1.5">'
                 f'<animate attributeName="r" values="64;118" dur="3s" begin="-{i*1.5}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="stroke-opacity" values=".55;0" dur="3s" begin="-{i*1.5}s" repeatCount="indefinite"/></circle>')
    b.append(f'<g><circle cx="{cx}" cy="{cy}" r="92" fill="none" stroke="{CYAN}" stroke-opacity=".45" stroke-width="1.5" stroke-dasharray="40 14 6 14"/>'
             f'<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="16s" repeatCount="indefinite"/></g>'
             f'<g><circle cx="{cx}" cy="{cy}" r="80" fill="none" stroke="{VIOLET}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="1 6" stroke-linecap="round"/>'
             f'<animateTransform attributeName="transform" type="rotate" values="360 {cx} {cy};0 {cx} {cy}" dur="22s" repeatCount="indefinite"/></g>')
    b.append(f'<path d="{hexp(64)}" fill="#0b1622" stroke="url(#brand)" stroke-width="2"/>')
    sh = f"M{cx} {cy-38}L{cx+30} {cy-26}V{cy+2}C{cx+30} {cy+22} {cx+16} {cy+34} {cx} {cy+42}C{cx-16} {cy+34} {cx-30} {cy+22} {cx-30} {cy+2}V{cy-26}Z"
    b.append(f'<path d="{sh}" fill="{CYAN}" fill-opacity=".10" stroke="{CYAN}" stroke-width="2"/>'
             f'<rect x="{cx-11}" y="{cy-2}" width="22" height="18" rx="3" fill="{CYAN}"/>'
             f'<path d="M{cx-7} {cy-2}V{cy-9}A7 7 0 0 1 {cx+7} {cy-9}V{cy-2}" fill="none" stroke="{CYAN}" stroke-width="2.5"/>'
             f'<circle cx="{cx}" cy="{cy+6}" r="2.5" fill="{BG}"/>')
    b.append(f'<text x="{cx}" y="{cy+128}" text-anchor="middle" class="m" font-size="11" fill="{CYAN}" letter-spacing="3">DEFENSE IN DEPTH</text>'
             f'<text x="{cx}" y="{cy+146}" text-anchor="middle" class="m" font-size="11" fill="{GREEN}">status: protected</text>'
             f'<text x="{cx}" y="{cy-112}" text-anchor="middle" class="m di" font-size="11" letter-spacing="2">SECURE BY DESIGN</text>')

    # controls
    qx, qy, qw, qh = 620, 56, 358, 322
    b.append(f'<rect x="{qx}" y="{qy}" width="{qw}" height="{qh}" rx="10" fill="{PANEL2}" stroke="{BORDER}"/>'
             f'<text x="{qx+16}" y="{qy+25}" class="m" font-size="11" fill="{CYAN}" letter-spacing="2">SECURITY CONTROLS</text>'
             f'<text x="{qx+qw-16}" y="{qy+25}" text-anchor="end" class="m di" font-size="11">7 / 7 enforced</text>'
             f'<line x1="{qx+16}" y1="{qy+36}" x2="{qx+qw-16}" y2="{qy+36}" stroke="{BORDER}"/>')
    ctrls = [("Identity & Access", "passkeys · email OTP · TOTP 2FA · RBAC"), ("Credential Storage", "Argon2id · salted SHA-256"),
             ("Transport & Headers", "TLS · HSTS · strict CSP"), ("Data Protection", "Postgres row-level security"),
             ("Abuse Prevention", "lockouts · IP blocks · rate limits"), ("OWASP Top 10", "injection · xss · ssrf · idor"),
             ("Detect & Respond", "security monitor · audit log")]
    for i, (t, s) in enumerate(ctrls):
        y = qy + 60 + i * 38
        b.append(f'<g style="animation:fadeUp .35s ease-out {0.4+i*0.15:.2f}s both">'
                 f'<rect x="{qx+16}" y="{y-12}" width="16" height="16" rx="4" fill="{GREEN}" fill-opacity=".15" stroke="{GREEN}"/>'
                 f'<path d="M{qx+20} {y-4}l3 3 6-6" fill="none" stroke="{GREEN}" stroke-width="2" stroke-linecap="round"/>'
                 f'<text x="{qx+42}" y="{y}" class="s t" font-size="13.5" font-weight="700">{esc(t)}</text>'
                 f'<text x="{qx+42}" y="{y+16}" class="m mu" font-size="10.5">{esc(s)}</text></g>')
    return svg(W, H, "\n".join(b), "", "Security operations: live event stream, defense-in-depth shield and enforced security controls")

# =====================================================================
# 8. FOOTER
# =====================================================================
def footer():
    W, H = 1000, 96
    css = (f".type2{{clip-path:inset(0 100% 0 0);animation:typ2 .9s steps(4) .4s forwards}}"
           "@keyframes typ2{to{clip-path:inset(0 0 0 0)}}")
    b = [defs_common(),
         f'<rect x="0" y="9.5" width="{W}" height="1" fill="url(#brand)" stroke-opacity=".6"/>',
         f'<text x="0" y="44" class="m" font-size="14"><tspan fill="{GREEN}">❯</tspan> <tspan fill="{CYAN}">~</tspan></text>'
         f'<text x="34" y="44" class="m t type2" font-size="14">exit</text>',
         f'<g style="animation:fadeIn .4s 1.5s both"><text x="0" y="70" class="m mu" font-size="12.5">connection to <tspan fill="{TEXT}">shehan@nirmana-kas</tspan> closed. thanks for stopping by.</text></g>',
         f'<text x="{W}" y="44" text-anchor="end" class="s t" font-size="14" font-weight="700">Secure <tspan fill="{DIM}">·</tspan> Intelligent <tspan fill="{DIM}">·</tspan> Scalable</text>',
         f'<text x="{W}" y="70" text-anchor="end" class="m di" font-size="12">© 2026 Shehan Nirmana</text>']
    return svg(W, H, "\n".join(b), css, "Footer")

# =====================================================================
# 9. IMPACT STATS
# =====================================================================
def impact():
    W, H = 1000, 250
    b = [defs_common(), window(W, H, "impact.json — by the numbers", right="updated 2026-12")]
    stats = [("39", "repositories", "public + private", CYAN), ("15+", "shipped products", "web · mobile · pc", VIOLET),
             ("190+", "production deploys", "Vercel · CI/CD", GREEN), ("10+", "ERP data tools", "Odoo 19 · ORAVA", AMBER),
             ("98K", "records per run", "streamed processing", BLUE), ("3", "UI languages", "EN · SI · TA", PINK)]
    tw, th, gx = 150, 160, 12
    x0 = (W - (6 * tw + 5 * gx)) / 2
    for i, (n, l, s_, col) in enumerate(stats):
        x, y = x0 + i * (tw + gx), 62
        b.append(f'<g style="animation:fadeUp .5s ease-out {0.15+i*0.12:.2f}s both">'
                 f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="10" fill="{PANEL}" stroke="{BORDER}"/>'
                 f'<rect x="{x}" y="{y}" width="{tw}" height="3" rx="1.5" fill="{col}"/>'
                 f'<text x="{x+16}" y="{y+62}" class="s" font-size="40" font-weight="800" fill="{col}" letter-spacing="-1">{n}</text>'
                 f'<text x="{x+16}" y="{y+92}" class="s t" font-size="14" font-weight="700">{l}</text>'
                 f'<text x="{x+16}" y="{y+111}" class="m mu" font-size="10.5">{esc(s_)}</text>')
        for k in range(8):
            bh = [6, 10, 8, 14, 11, 18, 15, 22][k]
            bx, by = x + 16 + k * 15, y + th - 14
            vs = [bh, bh*0.5, bh*1.0, bh*0.7, bh]
            d = f"{2.2+k*0.15:.2f}s"; bg = f"-{i*0.4+k*0.2:.1f}s"
            b.append(f'<rect x="{bx}" y="{by-bh}" width="9" height="{bh}" rx="2" fill="{col}" opacity="{0.25+0.08*k:.2f}">'
                     f'<animate attributeName="height" values="{";".join(f"{v:.0f}" for v in vs)}" dur="{d}" begin="{bg}" repeatCount="indefinite"/>'
                     f'<animate attributeName="y" values="{";".join(f"{by-round(v):.0f}" for v in vs)}" dur="{d}" begin="{bg}" repeatCount="indefinite"/></rect>')
        b.append('</g>')
    return svg(W, H, "\n".join(b), "", "Impact: 39 repositories, 15+ shipped products, 190+ production deploys, 10+ ERP tools, 98K records per run, 3 UI languages")

# =====================================================================
# 10. TECH STACK (uniform tiles with brand logos)
# =====================================================================
import json as _json
ICONS = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons.json")))

def _lum(hx):
    r, g, b_ = (int(hx[i:i+2], 16) / 255 for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b_

def stack():
    M = lambda txt, col: ("mono", txt, col)
    rows = [
        ("LANGUAGES", [("python", "Python"), ("typescript", "TypeScript"), ("javascript", "JavaScript"), ("dart", "Dart"),
                       (M("C#", "#a179dc"), "C#"), ("openjdk", "Java"), ("php", "PHP"), ("postgresql", "SQL"), ("cplusplus", "C++"),
                       ("c", "C"), ("html5", "HTML"), ("css", "CSS"), ("gnubash", "Bash"), (M("PS", "#5391FE"), "PowerShell")]),
        ("FRONTEND", [("nextdotjs", "Next.js"), ("react", "React"), ("vite", "Vite"), ("tailwindcss", "Tailwind"), ("threedotjs", "Three.js"),
                      ("greensock", "GSAP"), ("d3", "D3.js"), ("bootstrap", "Bootstrap"), ("figma", "Figma")]),
        ("MOBILE", [("flutter", "Flutter"), ("android", "Android"), ("androidstudio", "A. Studio"), ("firebase", "Firebase"), ("googlemaps", "Maps API")]),
        ("BACKEND", [("fastapi", "FastAPI"), ("dotnet", "ASP.NET"), ("flask", "Flask"), ("nodedotjs", "Node.js"), ("fastify", "Fastify"), ("django", "Django")]),
        ("DATA", [("postgresql", "Postgres"), ("supabase", "Supabase"), ("mongodb", "MongoDB"), (M("SQL", "#CC2927"), "SQL Server"),
                  ("mysql", "MySQL"), ("prisma", "Prisma"), ("sanity", "Sanity"), ("sqlite", "SQLite")]),
        ("AI / ML", [("tensorflow", "TensorFlow"), (M("EN", "#FF6F00"), "EfficientNet"), (M("CAM", "#f85149"), "Grad-CAM"),
                     ("numpy", "NumPy"), ("pandas", "pandas"), ("claude", "LLM Agents")]),
        ("ERP / DESKTOP", [("odoo", "Odoo 19"), ("qt", "PyQt5"), (M("Tk", "#3776AB"), "Tkinter"), (M("XL", "#3fb950"), "openpyxl"),
                           (M("PyI", "#f0b429"), "PyInstaller"), ("dotnet", "WinForms")]),
        ("DEVOPS / CLOUD", [("docker", "Docker"), ("githubactions", "Actions"), ("vercel", "Vercel"), (M("AWS", "#FF9900"), "AWS S3"),
                            ("turborepo", "Turborepo"), ("pnpm", "pnpm"), ("cloudinary", "Cloudinary"), ("resend", "Resend"), ("stripe", "Stripe"), ("linux", "Linux")]),
        ("TEST / SECURITY", [(M("PW", "#2EAD33"), "Playwright"), ("vitest", "Vitest"), ("kalilinux", "Kali"), ("webauthn", "Passkeys"),
                             ("jsonwebtokens", "JWT"), ("letsencrypt", "TLS"), ("owasp", "OWASP")]),
        ("TOOLS", [("git", "Git"), ("github", "GitHub"), (M("VS", "#007ACC"), "VS Code"), (M("VS", "#a179dc"), "Visual Studio"),
                   ("claude", "Claude Code"), ("githubcopilot", "Copilot"), ("blender", "Blender")]),
    ]
    TW, TH, G, PER = 64, 66, 9, 10
    X0, LBL = 200, 30
    lines = []
    for label, items in rows:
        for k in range(0, len(items), PER):
            lines.append((label if k == 0 else "", items[k:k+PER]))
    pitch = TH + 12
    W, H = 1000, 70 + len(lines) * pitch + 12
    b = [defs_common(), window(W, H, "package.json — tech stack", right=f"{sum(len(i) for _, i in rows)} technologies")]
    n = 0
    for r, (label, items) in enumerate(lines):
        y = 60 + r * pitch
        if label:
            if r:
                b.append(f'<line x1="{LBL}" y1="{y-6}" x2="{W-24}" y2="{y-6}" stroke="{BORDER}" stroke-opacity=".5" stroke-dasharray="2 4"/>')
            b.append(f'<text x="{LBL}" y="{y+30}" class="m" font-size="11" fill="{CYAN}" letter-spacing="2" font-weight="700">{esc(label)}</text>'
                     f'<rect x="{LBL}" y="{y+38}" width="22" height="2" rx="1" fill="url(#brand)"/>')
        for c, (ic, name) in enumerate(items):
            x = X0 + c * (TW + G)
            if isinstance(ic, tuple):
                col = ic[2]
                glyph = (f'<text x="{x+TW/2}" y="{y+33}" text-anchor="middle" class="s" font-size="{17 if len(ic[1])<3 else 14}" '
                         f'font-weight="800" fill="{col}">{esc(ic[1])}</text>')
            else:
                d = ICONS[ic]
                hx = d["h"]; L = _lum(hx)
                if L < 0.06: col = TEXT
                elif L < 0.4:
                    k = 0.45
                    col = "#" + "".join(f"{int(int(hx[i:i+2],16)+(255-int(hx[i:i+2],16))*k):02x}" for i in (0, 2, 4))
                else: col = "#" + hx
                sc = 26 / 24
                glyph = f'<path transform="translate({x+TW/2-13} {y+10}) scale({sc:.4f})" d="{d["p"]}" fill="{col}"/>'
            delay = 0.1 + n * 0.025
            b.append(f'<g style="animation:fadeUp .45s ease-out {delay:.2f}s both">'
                     f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" rx="11" fill="{PANEL}" stroke="{BORDER}"/>'
                     f'<rect x="{x}" y="{y}" width="{TW}" height="{TH}" rx="11" fill="none" stroke="{col}" stroke-opacity="0">'
                     f'<animate attributeName="stroke-opacity" values="0;0;.9;0;0" keyTimes="0;.45;.5;.6;1" dur="9s" begin="-{(n*0.73)%9:.2f}s" repeatCount="indefinite"/></rect>'
                     f'{glyph}'
                     f'<text x="{x+TW/2}" y="{y+TH-10}" text-anchor="middle" class="m mu" font-size="{9.5 if len(name)<=10 else 8.5}">{esc(name)}</text></g>')
            n += 1
    # vertical scan line
    b.append(f'<defs><linearGradient id="vs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/>'
             f'<stop offset="1" stop-color="{CYAN}" stop-opacity=".07"/></linearGradient></defs>'
             f'<rect y="40" width="80" height="{H-52}" fill="url(#vs)"><animate attributeName="x" values="{X0-80};{X0+10*(TW+G)-80}" dur="7s" repeatCount="indefinite"/></rect>')
    return svg(W, H, "\n".join(b), "", "Tech stack: " + ", ".join(nm for _, it in rows for _, nm in it))

# =====================================================================
# 11. IDE WORKSPACE
# =====================================================================
import re as _re
KW = {"from", "import", "def", "return", "await", "async", "for", "in", "if", "class", "with", "as"}
def _hl(line):
    out = []
    for tok in _re.findall(r'"""[^"]*"""|"[^"]*"|#.*|@\w+|\w+|\s+|.', line):
        if tok.startswith('"'): c = "#a5d6ff" if tok.startswith('"""') else "#7ee787"
        elif tok.startswith("#"): c = DIM
        elif tok.startswith("@"): c = AMBER
        elif tok in KW: c = "#ff7b72"
        elif tok in ("str", "dict", "list", "int"): c = "#ffa657"
        elif _re.match(r"^[A-Z]\w*$", tok): c = "#ffa657"
        elif _re.match(r"^\d+$", tok): c = "#79c0ff"
        else: c = None
        t = esc(tok)
        out.append(f'<tspan fill="{c}">{t}</tspan>' if c else t)
    return "".join(out)

def workspace():
    W, H = 1000, 540
    css = []
    b = [defs_common(), window(W, H, "", tabs=["agent_runtime.py", "page.tsx", "docker-compose.yml"], right="nirmana-kas — workspace")]
    # activity bar
    b.append(f'<rect x="1" y="38" width="44" height="{H-66}" fill="{PANEL2}"/><line x1="45.5" y1="38" x2="45.5" y2="{H-28}" stroke="{BORDER}"/>')
    for i, gl in enumerate(["▤", "⌕", "⑂", "▶", "◫"]):
        col = TEXT if i == 0 else DIM
        b.append(f'<text x="23" y="{72+i*40}" text-anchor="middle" class="s" font-size="17" fill="{col}">{gl}</text>')
    b.append(f'<rect x="1" y="56" width="2" height="24" fill="{CYAN}"/>')
    # explorer
    ex = 46
    b.append(f'<rect x="{ex}" y="38" width="196" height="{H-66}" fill="{PANEL}" fill-opacity=".6"/><line x1="{ex+196.5}" y1="38" x2="{ex+196.5}" y2="{H-28}" stroke="{BORDER}"/>'
             f'<text x="{ex+14}" y="60" class="m mu" font-size="10.5" letter-spacing="1.5">EXPLORER</text>')
    tree = [(0, "▾ nirmana-kas", None), (1, "▾ apps", None), (2, "web", "Next.js"), (2, "mobile", "Flutter"),
            (1, "▾ services", None), (2, "api", "FastAPI"), (2, "agents", "Python"), (3, "agent_runtime.py", "py"), (3, "tools.py", "py"),
            (2, "ml-grading", "TF"), (1, "▾ erp", None), (2, "odoo_addons", "Odoo"), (1, "▸ infra", None),
            (1, "docker-compose.yml", "yml"), (1, "turbo.json", "json"), (1, "README.md", "md")]
    dotc = {"Next.js": TEXT, "Flutter": BLUE, "FastAPI": GREEN, "Python": AMBER, "py": AMBER, "TF": "#FF6F00", "Odoo": PINK,
            "yml": RED, "json": AMBER, "md": BLUE}
    for i, (lv, name, kind) in enumerate(tree):
        y = 84 + i * 22
        x = ex + 14 + lv * 13
        if name == "agent_runtime.py":
            b.append(f'<rect x="{ex+1}" y="{y-15}" width="194" height="21" fill="{VIOLET}" fill-opacity=".16"/><rect x="{ex+1}" y="{y-15}" width="2" height="21" fill="{VIOLET}"/>')
        if kind:
            b.append(f'<circle cx="{x+3}" cy="{y-4}" r="3.2" fill="{dotc.get(kind, MUTED)}"/>')
            x += 12
        col = TEXT if (kind is None or name == "agent_runtime.py") else "#c9d1d9"
        b.append(f'<text x="{x}" y="{y}" class="m" font-size="12" fill="{col}">{esc(name)}</text>')
        if kind and kind not in ("py", "yml", "json", "md"):
            b.append(f'<text x="{ex+186}" y="{y}" text-anchor="end" class="m di" font-size="9.5">{kind}</text>')
    # editor
    ed = ex + 197
    b.append(f'<text x="{ed+16}" y="58" class="m di" font-size="11">services › agents › <tspan fill="{MUTED}">agent_runtime.py</tspan> › <tspan fill="{AMBER}">run</tspan></text>')
    code = [
        'from agents import Agent, tool',
        'from rag import Retriever',
        'from erp import odoo',
        '',
        '@tool',
        'def query_erp(sku: str) -> dict:',
        '    """Look up a product template in Odoo 19."""',
        '    return odoo.search_read("product.template", sku=sku)',
        '',
        'agent = Agent(',
        '    model="claude",',
        '    tools=[query_erp, Retriever(k=12)],',
        '    guardrails=["pii", "policy"],',
        ')',
        '',
        'result = await agent.run("Decode SSKU F00EMFTB → build BOM")',
    ]
    D = 18.0
    t = 0.5
    lh = 17.5
    for i, line in enumerate(code):
        y = 80 + i * lh
        b.append(f'<text x="{ed+34}" y="{y}" text-anchor="end" class="m di" font-size="11.5">{i+1}</text>')
        if not line:
            continue
        n = len(line)
        dur = max(0.12, n * 0.018)
        s0, s1 = t / D * 100, (t + dur) / D * 100
        css.append(f"@keyframes cl{i}{{0%{{clip-path:inset(0 100% 0 0)}}{s0:.2f}%{{clip-path:inset(0 100% 0 0);animation-timing-function:steps({n},end)}}"
                   f"{s1:.2f}%{{clip-path:inset(0 0 0 0)}}94%{{clip-path:inset(0 0 0 0);opacity:1}}97%{{opacity:0}}100%{{opacity:0;clip-path:inset(0 100% 0 0)}}}}")
        b.append(f'<text x="{ed+48}" y="{y}" class="m" font-size="12.5" fill="#c9d1d9" xml:space="preserve" style="animation:cl{i} {D}s linear infinite">{_hl(line)}</text>')
        t += dur + 0.08
    code_end = t
    # active line highlight + caret on last line
    ly = 80 + (len(code) - 1) * lh
    b.append(f'<rect x="{ed+1}" y="{ly-14}" width="{W-ed-90}" height="19" fill="#fff" fill-opacity=".03"/>')
    # minimap
    mx = W - 70
    b.append(f'<line x1="{mx-8.5}" y1="64" x2="{mx-8.5}" y2="350" stroke="{BORDER}" stroke-opacity=".5"/>')
    for i, line in enumerate(code):
        if line:
            ind = len(line) - len(line.lstrip())
            b.append(f'<rect x="{mx + ind*0.8}" y="{70+i*5}" width="{min(52, len(line.strip())*0.85):.1f}" height="2.5" rx="1" fill="{MUTED}" opacity=".45"/>')
    b.append(f'<rect x="{mx-4}" y="66" width="62" height="86" fill="#fff" fill-opacity=".05"/>')
    # terminal panel
    ty = 368
    b.append(f'<line x1="{ed}" y1="{ty-.5}" x2="{W-1}" y2="{ty-.5}" stroke="{BORDER}"/>'
             f'<rect x="{ed}" y="{ty}" width="{W-ed-1}" height="{H-28-ty}" fill="{PANEL2}" fill-opacity=".85"/>'
             f'<text x="{ed+16}" y="{ty+20}" class="m" font-size="11" fill="{TEXT}" letter-spacing="1">TERMINAL</text>'
             f'<rect x="{ed+16}" y="{ty+25}" width="62" height="1.5" fill="{CYAN}"/>'
             f'<text x="{ed+100}" y="{ty+20}" class="m di" font-size="11" letter-spacing="1">PROBLEMS   OUTPUT   PORTS</text>'
             f'<text x="{W-18}" y="{ty+20}" text-anchor="end" class="m di" font-size="11">zsh · services/agents</text>')
    term = [(f'<tspan fill="{GREEN}">❯</tspan> pnpm turbo run test lint --filter=...[HEAD]', 0.0),
            (f'<tspan fill="{GREEN}">✓</tspan> agents:test   <tspan fill="{MUTED}">24 passed</tspan>   <tspan fill="{DIM}">1.8s</tspan>    '
             f'<tspan fill="{GREEN}">✓</tspan> api:test   <tspan fill="{MUTED}">41 passed</tspan>   <tspan fill="{DIM}">2.3s</tspan>', 1.6),
            (f'<tspan fill="{GREEN}">✓</tspan> web:e2e   <tspan fill="{MUTED}">13 screens · playwright</tspan>    '
             f'<tspan fill="{GREEN}">✓</tspan> lint   <tspan fill="{MUTED}">0 problems</tspan>   <tspan fill="{CYAN}">FULL TURBO</tspan>', 2.4),
            (f'<tspan fill="{GREEN}">❯</tspan> docker compose up -d   <tspan fill="{GREEN}">✔</tspan> <tspan fill="{MUTED}">5/5 services healthy</tspan>   '
             f'<tspan fill="{GREEN}">❯</tspan> vercel deploy --prod   <tspan fill="{GREEN}">✔ live</tspan>', 3.4)]
    for i, (txt, dt) in enumerate(term):
        tt = code_end + 0.4 + dt
        p0 = tt / D * 100
        css.append(f"@keyframes tl{i}{{0%{{opacity:0}}{p0:.2f}%{{opacity:0}}{p0+1.5:.2f}%{{opacity:1}}94%{{opacity:1}}97%{{opacity:0}}100%{{opacity:0}}}}")
        b.append(f'<text x="{ed+16}" y="{ty+50+i*22}" class="m t" font-size="12" xml:space="preserve" style="animation:tl{i} {D}s linear infinite">{txt}</text>')
    # progress bar while tests run
    p0, p1 = (code_end + 0.5) / D * 100, (code_end + 2.4) / D * 100
    css.append(f"@keyframes pb{{0%{{transform:scaleX(0);opacity:0}}{p0:.2f}%{{transform:scaleX(0);opacity:1}}{p1:.2f}%{{transform:scaleX(1);opacity:1}}94%{{transform:scaleX(1);opacity:1}}97%{{opacity:0}}100%{{opacity:0}}}}")
    b.append(f'<rect x="{ed}" y="{ty}" width="{W-ed-1}" height="2" fill="url(#brand)" style="transform-origin:{ed}px 0;animation:pb {D}s linear infinite"/>')
    # status bar
    sy = H - 28
    b.append(f'<path d="M1 {sy}H{W-1}V{H-13}A12 12 0 0 1 {W-13} {H-1}H13A12 12 0 0 1 1 {H-13}Z" fill="{PANEL}"/>'
             f'<line x1="1" y1="{sy-.5}" x2="{W-1}" y2="{sy-.5}" stroke="{BORDER}"/>'
             f'<path d="M1 {sy}H196V{H-1}H13A12 12 0 0 1 1 {H-13}Z" fill="{VIOLET}" fill-opacity=".9"/>'
             f'<text x="14" y="{sy+18}" class="m" font-size="12" fill="#0d1117" font-weight="700">⎇ feat/agent-runtime</text>'
             f'<text x="214" y="{sy+18}" class="m mu" font-size="12" xml:space="preserve">⟳ 0↓ 1↑   <tspan fill="{GREEN}">✓</tspan> 78 tests passing</text>'
             f'<text x="{W-16}" y="{sy+18}" text-anchor="end" class="m mu" font-size="12" xml:space="preserve">Ln 16, Col 58   UTF-8   Python 3.12 (.venv)</text>')
    return svg(W, H, "\n".join(b), "".join(css), "IDE workspace: monorepo explorer, agent runtime code being written, and a terminal running tests and deploys")


def main():
    files = {
        "hero.svg": hero(), "about.svg": about(), "architecture.svg": architecture(),
        "agents.svg": agents(), "pipeline.svg": pipeline(), "security.svg": security(), "footer.svg": footer(), "stack.svg": stack(), "workspace.svg": workspace(),
    }
    heads = [("01", "Profile", "neofetch"), ("02", "Engineering Workspace", "vscode · live"), ("03", "What I Build", "architecture"),
             ("04", "Agentic AI", "orchestrator.py"), ("05", "Tech Stack", "package.json"), ("06", "DevOps & Delivery", "ci-cd.yml"),
             ("07", "Security", "SECURITY.md"), ("08", "GitHub Analytics", "metrics"), ("09", "Contact", "connect.sh")]
    for n, t, tag in heads:
        files[f"h{n}.svg"] = header(n, t, tag)
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
    print("wrote", len(files), "files")


if __name__ == "__main__":
    main()
