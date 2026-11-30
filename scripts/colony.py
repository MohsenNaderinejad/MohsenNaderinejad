"""Run an ant colony on a fresh random TSP and draw the result as an animated SVG.

Run daily by .github/workflows/colony.yml. The map is seeded by the date, so
every day gets a new instance and the same day always reproduces the same one.
Standard library only.
"""
import datetime
import math
import random
import sys

W, H, PAD = 900, 380, 40
N_CITIES, N_ANTS, ITERS = 40, 30, 150
ALPHA, BETA, RHO = 1.0, 3.0, 0.1
OUT = sys.argv[1] if len(sys.argv) > 1 else "assets/colony.svg"

today = datetime.date.today()
rng = random.Random(today.isoformat())
cities = [(rng.uniform(PAD, W - PAD), rng.uniform(PAD + 10, H - PAD - 30)) for _ in range(N_CITIES)]
n = len(cities)
D = [[math.dist(a, b) or 1e-9 for b in cities] for a in cities]


def length(t):
    return sum(D[t[i]][t[(i + 1) % n]] for i in range(n))


def greedy():
    t, seen = [0], {0}
    while len(t) < n:
        i = t[-1]
        j = min((j for j in range(n) if j not in seen), key=lambda j: D[i][j])
        t.append(j)
        seen.add(j)
    return t


def two_opt(t):
    improved = True
    while improved:
        improved = False
        for i in range(n - 1):
            for k in range(i + 2, n):
                a, b, c, d = t[i], t[i + 1], t[k], t[(k + 1) % n]
                if a != d and D[a][c] + D[b][d] < D[a][b] + D[c][d] - 1e-9:
                    t[i + 1:k + 1] = reversed(t[i + 1:k + 1])
                    improved = True
    return t


def build(tau):
    t = [rng.randrange(n)]
    seen = {t[0]}
    while len(t) < n:
        i = t[-1]
        cand = [j for j in range(n) if j not in seen]
        w = [tau[i][j] ** ALPHA * (1 / D[i][j]) ** BETA for j in cand]
        j = rng.choices(cand, weights=w)[0]
        t.append(j)
        seen.add(j)
    return t


nn_len = length(greedy())
tau = [[n / nn_len] * n for _ in range(n)]
best, best_len, snaps = None, math.inf, []
for it in range(ITERS):
    tours = [build(tau) for _ in range(N_ANTS)]
    for t in tours:
        L = length(t)
        if L < best_len:
            best = two_opt(t[:])
            best_len = length(best)
            snaps.append((it + 1, best[:], best_len))
    for i in range(n):
        for j in range(n):
            tau[i][j] *= 1 - RHO
    for t in tours:
        L = length(t)
        for i in range(n):
            u, v = t[i], t[(i + 1) % n]
            tau[u][v] += 1 / L
            tau[v][u] += 1 / L

# keep at most 7 snapshots, always including the first and the last
if len(snaps) > 7:
    idx = sorted({round(k * (len(snaps) - 1) / 6) for k in range(7)})
    snaps = [snaps[k] for k in idx]
gain = (1 - best_len / nn_len) * 100

# ---- SVG ----
CYCLE = 2.2 * len(snaps) + 3
LAST_DELAY = 2.2 * (len(snaps) - 1)
mx = max(tau[i][j] for i in range(n) for j in range(i + 1, n))
o = []
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
         f'aria-label="Ant colony on a {n}-city TSP, {today}">')
o.append('<style>'
         '.f{font:400 13px "IBM Plex Mono",Consolas,"Courier New",monospace;fill:#9aa2b0}'
         '.h{fill:#f2a541}'
         '.t{fill:none;stroke:#ffd38a;stroke-width:2.6;stroke-linejoin:round;opacity:0}'
         f'@keyframes s{{0%{{opacity:0}}3%{{opacity:1}}{100 * 2.2 / CYCLE:.1f}%{{opacity:1}}{100 * 2.6 / CYCLE:.1f}%{{opacity:0}}100%{{opacity:0}}}}'
         f'@keyframes last{{0%{{opacity:0}}3%{{opacity:1}}{100 * (CYCLE - LAST_DELAY - 0.4) / CYCLE:.1f}%{{opacity:1}}{100 * (CYCLE - LAST_DELAY) / CYCLE:.1f}%{{opacity:0}}100%{{opacity:0}}}}'
         '.lbl{opacity:0}'
         '</style>')
o.append(f'<rect width="{W}" height="{H}" rx="12" fill="#0e0f12"/>')
for i in range(n):
    for j in range(i + 1, n):
        s = tau[i][j] / mx
        if s > 0.05:
            (x1, y1), (x2, y2) = cities[i], cities[j]
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                     f'stroke="#f2a541" stroke-opacity="{s * 0.45:.3f}" stroke-width="2"/>')
for k, (it, t, L) in enumerate(snaps):
    pts = " ".join(f"{cities[c][0]:.1f},{cities[c][1]:.1f}" for c in t + [t[0]])
    final = k == len(snaps) - 1
    delay = 2.2 * k
    anim = (f'animation:last {CYCLE}s {delay}s infinite backwards' if final
            else f'animation:s {CYCLE}s {delay}s infinite backwards')
    o.append(f'<polyline class="t" points="{pts}" style="{anim}"/>')
    o.append(f'<text class="f lbl" x="{W - PAD}" y="28" text-anchor="end" style="{anim}">'
             f'iteration {it} · tour {L / 10:.1f}</text>')
for x, y in cities:
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#0e0f12" stroke="#eef0f3" stroke-width="1.6"/>')
o.append(f'<text class="f" x="{PAD}" y="{H - 18}"><tspan class="h">colony of {today}</tspan>'
         f'  {n} cities · {N_ANTS} ants · {gain:.1f}% shorter than greedy, with 2-opt</text>')
o.append('</svg>')
with open(OUT, "w") as fh:
    fh.write("\n".join(o))
print(f"{today}: best {best_len:.1f}, greedy {nn_len:.1f}, gain {gain:.1f}%, {len(snaps)} snapshots")
