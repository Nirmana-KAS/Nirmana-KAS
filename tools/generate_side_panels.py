#!/usr/bin/env python3
"""Side panels for the GitHub Analytics row: capability radar + engineering core.
Usage: python gen_extra.py <out_dir>
"""
import math, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
sys.argv = [sys.argv[0], OUT]
from generate_assets import svg, defs_common, esc, BG, PANEL, PANEL2, BORDER, TEXT, MUTED, DIM, CYAN, VIOLET, GREEN, AMBER, BLUE, PINK

os.makedirs(OUT, exist_ok=True)
W, H = 300, 190  # same 300-wide card proportions as github-readme-stats


def frame(title, right, right_col=DIM):
    return (f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{BG}" stroke="{BORDER}"/>'
            f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="url(#dots)" opacity=".5"/>'
            f'<text x="16" y="24" class="m" font-size="10.5" font-weight="700" fill="{CYAN}" letter-spacing="1.6">{esc(title)}</text>'
            f'<text x="{W-16}" y="24" text-anchor="end" class="m" font-size="10" fill="{right_col}">{right}</text>')


def radar():
    cx, cy, R = 150, 104, 50
    axes = [("Full Stack", 0.96), ("AI / ML", 0.86), ("Agentic AI", 0.9), ("ERP", 0.92), ("Security", 0.84), ("DevOps", 0.88)]
    n = len(axes)
    ang = [math.radians(-90 + i * 360 / n) for i in range(n)]
    pt = lambda i, r: (cx + math.cos(ang[i]) * r, cy + math.sin(ang[i]) * r)
    poly = lambda rs: " ".join(f"{pt(i, r)[0]:.1f},{pt(i, r)[1]:.1f}" for i, r in enumerate(rs))

    b = [defs_common(),
         f'<defs><linearGradient id="rf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".45"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".25"/></linearGradient>'
         f'<radialGradient id="sw"><stop offset="0" stop-color="{CYAN}" stop-opacity=".0"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".22"/></radialGradient></defs>',
         frame("CAPABILITY MAP", "6 / 6 online", GREEN)]
    # grid rings + spokes
    for k in (1, 2, 3):
        b.append(f'<polygon points="{poly([R*k/3]*n)}" fill="none" stroke="{BORDER}" stroke-width="1"/>')
    for i in range(n):
        x, y = pt(i, R)
        b.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{BORDER}"/>')
    # sweep
    sx, sy = pt(0, R)
    b.append(f'<g><path d="M{cx} {cy}L{cx} {cy-R}A{R} {R} 0 0 1 {cx + R*math.sin(math.radians(50)):.1f} {cy - R*math.cos(math.radians(50)):.1f}Z" fill="url(#sw)"/>'
             f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-R}" stroke="{CYAN}" stroke-opacity=".7"/>'
             f'<animateTransform attributeName="transform" type="rotate" values="0 {cx} {cy};360 {cx} {cy}" dur="6s" repeatCount="indefinite"/></g>')
    # data polygon: grow in, then breathe
    full = [R * v for _, v in axes]
    alt = [R * min(1, v + (0.04 if i % 2 else -0.03)) for i, (_, v) in enumerate(axes)]
    zero = [2] * n
    b.append(f'<polygon points="{poly(zero)}" fill="url(#rf)" stroke="url(#brand)" stroke-width="1.8" stroke-linejoin="round">'
             f'<animate attributeName="points" values="{poly(zero)};{poly(full)}" dur="1.4s" begin="0s" fill="freeze" calcMode="spline" keySplines=".16 1 .3 1"/>'
             f'<animate attributeName="points" values="{poly(full)};{poly(alt)};{poly(full)}" dur="4s" begin="1.4s" repeatCount="indefinite"/></polygon>')
    for i, (label, v) in enumerate(axes):
        x, y = pt(i, R * v)
        col = [CYAN, VIOLET, BLUE, PINK, GREEN, AMBER][i]
        b.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{col}" filter="url(#glow)" opacity="0">'
                 f'<animate attributeName="opacity" values="0;1" dur=".3s" begin="{1.1+i*0.08:.2f}s" fill="freeze"/></circle>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="none" stroke="{col}">'
                 f'<animate attributeName="r" values="3;9" dur="2.4s" begin="{1.5+i*0.3:.1f}s" repeatCount="indefinite"/>'
                 f'<animate attributeName="stroke-opacity" values=".8;0" dur="2.4s" begin="{1.5+i*0.3:.1f}s" repeatCount="indefinite"/></circle>')
        lx, ly = pt(i, R + 16)
        anchor = "middle" if abs(math.cos(ang[i])) < 0.2 else ("start" if math.cos(ang[i]) > 0 else "end")
        b.append(f'<text x="{lx:.1f}" y="{ly + 4:.1f}" text-anchor="{anchor}" class="m" font-size="10.5" fill="{TEXT}">{esc(label)}</text>')
    return svg(W, H, "\n".join(b), "", "Capability map: Full Stack, AI/ML, Agentic AI, ERP, Security, DevOps")


def core():
    cx, cy = 78, 112
    b = [defs_common(),
         f'<defs><radialGradient id="cg"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".9"/><stop offset=".6" stop-color="{BLUE}" stop-opacity=".35"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient></defs>',
         frame("ENGINEERING CORE", "")]
    b.append(f'<circle cx="{W-62}" cy="20.5" r="3.5" fill="{GREEN}" class="pulse"/><text x="{W-16}" y="24" text-anchor="end" class="m" font-size="10" fill="{GREEN}">ONLINE</text>')
    # reactor
    b.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="url(#cg)" opacity=".55"><animate attributeName="r" values="40;48;40" dur="2.6s" repeatCount="indefinite"/></circle>')
    for r, dash, col, dur, rev in [(52, "2 6", CYAN, 14, False), (44, "28 10", VIOLET, 9, True), (36, "4 4", BLUE, 6, False)]:
        frm, to = ("360", "0") if rev else ("0", "360")
        b.append(f'<g><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-opacity=".7" stroke-width="1.6" stroke-dasharray="{dash}" stroke-linecap="round"/>'
                 f'<animateTransform attributeName="transform" type="rotate" values="{frm} {cx} {cy};{to} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/></g>')
    hexp = "M" + "L".join(f"{cx + 24*math.cos(math.radians(60*k-90)):.1f} {cy + 24*math.sin(math.radians(60*k-90)):.1f}" for k in range(6)) + "Z"
    b.append(f'<path d="{hexp}" fill="#120e2a" stroke="url(#brand)" stroke-width="2"/>'
             f'<text x="{cx}" y="{cy+5}" text-anchor="middle" class="m" font-size="15" font-weight="800" fill="{TEXT}">SN</text>')
    # orbiting spark
    b.append(f'<circle r="3" fill="#fff" filter="url(#glow)"><animateMotion dur="3.5s" repeatCount="indefinite" path="M{cx-52} {cy}a52 52 0 1 0 104 0a52 52 0 1 0 -104 0"/></circle>')
    # strength meters
    meters = [("problem solving", 0.97, CYAN), ("ownership", 0.95, VIOLET), ("ship speed", 0.92, GREEN), ("fast learner", 0.98, AMBER)]
    x0, bw = 152, 130
    for i, (label, v, col) in enumerate(meters):
        y = 52 + i * 30
        b.append(f'<text x="{x0}" y="{y}" class="m" font-size="10.5" fill="{TEXT}">{label}</text>'
                 f'<rect x="{x0}" y="{y+6}" width="{bw}" height="5" rx="2.5" fill="{PANEL}" stroke="{BORDER}" stroke-width=".5"/>'
                 f'<rect x="{x0}" y="{y+6}" width="0" height="5" rx="2.5" fill="{col}">'
                 f'<animate attributeName="width" values="0;{bw*v:.0f}" dur="1.2s" begin="{0.3+i*0.15:.2f}s" fill="freeze" calcMode="spline" keySplines=".16 1 .3 1"/>'
                 f'<animate attributeName="opacity" values="1;.6;1" dur="2.2s" begin="{1.6+i*0.3:.1f}s" repeatCount="indefinite"/></rect>'
                 f'<circle cx="{x0}" cy="{y+8.5}" r="3" fill="#fff" opacity="0" filter="url(#glow)">'
                 f'<animate attributeName="cx" values="{x0};{x0+bw*v:.0f}" dur="1.2s" begin="{0.3+i*0.15:.2f}s" fill="freeze" calcMode="spline" keySplines=".16 1 .3 1"/>'
                 f'<animate attributeName="opacity" values="0;1" dur=".2s" begin="{0.3+i*0.15:.2f}s" fill="freeze"/></circle>')
    b.append(f'<text x="16" y="{H-14}" class="m" font-size="10" fill="{MUTED}">mode: <tspan fill="{TEXT}">build</tspan> · secure · automate · <tspan fill="{GREEN}">ship</tspan></text>')
    return svg(W, H, "\n".join(b), "", "Engineering core: problem solving, ownership, ship speed, fast learner")


for name, content in {"radar.svg": radar(), "core.svg": core()}.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)
print("ok")
