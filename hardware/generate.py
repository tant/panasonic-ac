#!/usr/bin/env python3
"""Build the XIAO ESP32-S3 <-> Panasonic CN-CNT carrier board.

Run with KiCad's bundled Python:
    python3 generate.py <KiCad footprints dir> <Seeed XIAO footprint dir>

Top side: XIAO module and AC connector. Bottom side: all SMD parts.
"""
import heapq
import os
import sys

import pcbnew

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pana-xiao.kicad_pcb")
KFP, XFP = sys.argv[1], sys.argv[2]
mm, V = pcbnew.FromMM, lambda x, y: pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y))

# Board outline, XIAO centre at (0,0), +x towards the USB connector
X0, X1, Y0, Y1 = -22.6, 10.8, -10.2, 10.2
GRID, CLEAR, VIA_D, VIA_DRILL = 0.2, 0.22, 0.6, 0.3
WIDTH = {"+5V": 0.6, "AC_5V": 0.6, "GND": 0.5, "+3V3": 0.4}

# ref: (library, footprint, value, x, y, rotation, bottom side, {pad: net})
R = ("Resistor_SMD", "R_0603_1608Metric", "10k")
Q = ("Package_TO_SOT_SMD", "SOT-23", "BSS138")
PARTS = {
    "U1": (None, "XIAO-ESP32-S3-DIP", "XIAO ESP32-S3", 0, 0, 0, False,
           {"5": "ESP_TX", "6": "ESP_RX", "12": "+3V3", "13": "GND", "14": "+5V", "11": "BTN"}),
    # CN-CNT order: 1 = 5V, 2 = AC TX, 3 = AC RX, 4 = 12V (not connected), 5 = GND
    "J1": ("local", "JST_PA_S05B-PASK-2", "CN-CNT", -14.2, -4, 270, False,
           {"1": "AC_5V", "2": "AC_TX", "3": "AC_RX", "5": "GND"}),
    # BSS138 SOT-23: 1 = gate, 2 = source (3.3V side), 3 = drain (5V side)
    "Q1": (*Q, -6.2, -3.2, 0, True, {"1": "+3V3", "2": "ESP_RX", "3": "AC_TX"}),
    "Q2": (*Q, -1.6, -3.2, 0, True, {"1": "+3V3", "2": "ESP_TX", "3": "AC_RX"}),
    "R1": (*R, -8.6, 0.2, 90, True, {"1": "AC_TX", "2": "+5V"}),
    "R2": (*R, -5.8, 0.2, 90, True, {"1": "ESP_RX", "2": "+3V3"}),
    "R3": (*R, -3.2, 0.4, 90, True, {"1": "AC_RX", "2": "+5V"}),
    "R4": (*R, -1.0, 0.4, 90, True, {"1": "ESP_TX", "2": "+3V3"}),
    "D1": ("Diode_SMD", "D_SOD-123", "1N5819W", -6.6, 4.4, 0, True, {"1": "+5V", "2": "AC_5V"}),
    # factory-reset button on D10 (GPIO9), pulled up inside the ESP32
    "SW1": ("Button_Switch_SMD", "SW_SPST_B3U-1000P", "RESET", -1.4, 4.6, 0, True, {"1": "BTN", "2": "GND"}),
    "C1": ("Capacitor_SMD", "CP_Elec_6.3x5.4", "100uF 16V", 5.2, 0.6, 0, True, {"1": "+5V", "2": "GND"}),
}

board = pcbnew.BOARD()
nets = {}
for part in PARTS.values():
    for name in part[7].values():
        if name not in nets:
            nets[name] = pcbnew.NETINFO_ITEM(board, name)
            board.Add(nets[name])

pads = []
for ref, (lib, name, value, x, y, rot, bottom, netmap) in PARTS.items():
    path = os.path.join(os.path.dirname(OUT), "lib.pretty") if lib == "local" else f"{KFP}/{lib}.pretty" if lib else XFP
    f = pcbnew.FootprintLoad(path, name)
    f.SetReference(ref)
    f.SetValue(value)
    f.SetPosition(V(x, y))
    board.Add(f)
    if bottom:
        f.Flip(V(x, y), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    f.SetOrientationDegrees(rot)
    f.Reference().SetVisible(False)
    f.Value().SetVisible(False)
    for item in list(f.GraphicalItems()):
        # the XIAO outline would be clipped by the board edge and its own pads
        if isinstance(item, pcbnew.PCB_TEXT):
            f.Remove(item)
        elif ref == "U1" and item.GetLayer() == pcbnew.F_SilkS:
            item.SetLayer(pcbnew.F_Fab)
    for p in f.Pads():
        if p.GetNumber() in netmap:
            p.SetNet(nets[netmap[p.GetNumber()]])
        pads.append(p)


def box(item):
    b = item.GetBoundingBox()
    t = pcbnew.ToMM
    return t(b.GetLeft()), t(b.GetTop()), t(b.GetRight()), t(b.GetBottom())


# ---------------- two-layer grid router ----------------
LAYERS = (pcbnew.F_Cu, pcbnew.B_Cu)
NX, NY = int(round((X1 - X0) / GRID)) + 1, int(round((Y1 - Y0) / GRID)) + 1
pt = lambda i, j: (X0 + i * GRID, Y0 + j * GRID)
tracks = []  # (layer, x1, y1, x2, y2, half_width, net)
vias = []    # (x, y, net)


def cells(x0, y0, x1, y1):
    for i in range(max(0, int((x0 - X0) / GRID)), min(NX, int((x1 - X0) / GRID) + 2)):
        for j in range(max(0, int((y0 - Y0) / GRID)), min(NY, int((y1 - Y0) / GRID) + 2)):
            x, y = pt(i, j)
            if x0 <= x <= x1 and y0 <= y <= y1:
                yield i, j


def seg_cells(x1, y1, x2, y2, r):
    for i, j in cells(min(x1, x2) - r, min(y1, y2) - r, max(x1, x2) + r, max(y1, y2) + r):
        x, y = pt(i, j)
        dx, dy = x2 - x1, y2 - y1
        t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy or 1)))
        if (x - x1 - t * dx) ** 2 + (y - y1 - t * dy) ** 2 < r * r:
            yield i, j


def blocked(net, half):
    """Cells a track centre of this half width must not enter, per layer."""
    out = [set(), set()]
    grow = CLEAR + half
    for p in pads:
        if p.GetNetname() == net:
            continue
        x0, y0, x1, y1 = box(p)
        for k, layer in enumerate(LAYERS):
            if p.IsOnLayer(layer) or p.HasHole():
                out[k].update(cells(x0 - grow, y0 - grow, x1 + grow, y1 + grow))
    for k, x1, y1, x2, y2, h, n in tracks:
        if n != net:
            out[k].update(seg_cells(x1, y1, x2, y2, h + grow))
    for x, y, n in vias:
        if n != net:
            for s in out:
                s.update(seg_cells(x, y, x, y, VIA_D / 2 + grow))
    edge = 0.35 + half
    for i in range(NX):
        for j in range(NY):
            x, y = pt(i, j)
            if not (X0 + edge <= x <= X1 - edge and Y0 + edge <= y <= Y1 - edge):
                out[0].add((i, j))
                out[1].add((i, j))
    return out


def terminals(p):
    x0, y0, x1, y1 = box(p)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    inner = list(cells(cx - (x1 - x0) / 4, cy - (y1 - y0) / 4, cx + (x1 - x0) / 4, cy + (y1 - y0) / 4))
    return {(k, i, j) for i, j in inner for k, layer in enumerate(LAYERS) if p.IsOnLayer(layer) or p.HasHole()}


def route(net):
    half = WIDTH.get(net, 0.3) / 2
    mine = [p for p in pads if p.GetNetname() == net]
    no = blocked(net, half)
    no_via = blocked(net, VIA_D / 2)
    for p in pads:  # never drill through any pad, including this net's own
        x0, y0, x1, y1 = box(p)
        c = set(cells(x0 - VIA_D / 2, y0 - VIA_D / 2, x1 + VIA_D / 2, y1 + VIA_D / 2))
        no_via[0] |= c
        no_via[1] |= c
    tree = terminals(mine[0])
    todo = mine[1:]
    while todo:
        goals = {}
        for p in todo:
            for t in terminals(p):
                goals[t] = p
        queue = [(0, s, None) for s in tree]
        came = {}
        hit = None
        while queue:
            cost, node, prev = heapq.heappop(queue)
            if node in came:
                continue
            came[node] = prev
            if node in goals:
                hit = node
                break
            k, i, j = node
            for di, dj, step in ((1, 0, 1), (-1, 0, 1), (0, 1, 1), (0, -1, 1),
                                 (1, 1, 1.42), (1, -1, 1.42), (-1, 1, 1.42), (-1, -1, 1.42)):
                a, b = i + di, j + dj
                if 0 <= a < NX and 0 <= b < NY and (a, b) not in no[k] and (k, a, b) not in came:
                    turn = 0
                    if prev and (i - prev[1], j - prev[2]) != (di, dj):
                        turn = 0.2
                    heapq.heappush(queue, (cost + step + turn, (k, a, b), node))
            if (i, j) not in no_via[0] and (i, j) not in no_via[1] and (1 - k, i, j) not in came:
                heapq.heappush(queue, (cost + 12, (1 - k, i, j), node))
        assert hit, f"no route for {net}"
        path = [hit]
        while came[path[-1]]:
            path.append(came[path[-1]])
        # merge straight runs into single segments
        start = path[0]
        for n in range(1, len(path)):
            a, b = path[n - 1], path[n]
            nxt = path[n + 1] if n + 1 < len(path) else None
            if a[0] != b[0]:
                vias.append((*pt(a[1], a[2]), net))
                start = b
                continue
            if nxt and nxt[0] == b[0] and (nxt[1] - b[1], nxt[2] - b[2]) == (b[1] - a[1], b[2] - a[2]):
                continue
            tracks.append((b[0], *pt(start[1], start[2]), *pt(b[1], b[2]), half, net))
            start = b
        tree |= set(path) | terminals(goals[hit])
        todo.remove(goals[hit])


for net in ("ESP_RX", "ESP_TX", "AC_TX", "AC_RX", "AC_5V", "BTN", "+3V3", "+5V", "GND"):
    route(net)

for k, x1, y1, x2, y2, h, n in tracks:
    t = pcbnew.PCB_TRACK(board)
    t.SetStart(V(x1, y1))
    t.SetEnd(V(x2, y2))
    t.SetWidth(mm(2 * h))
    t.SetLayer(LAYERS[k])
    t.SetNet(nets[n])
    board.Add(t)
for x, y, n in vias:
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(V(x, y))
    v.SetWidth(mm(VIA_D))
    v.SetDrill(mm(VIA_DRILL))
    v.SetNet(nets[n])
    board.Add(v)

# ---------------- outline, ground pours, silkscreen ----------------
corners = [(X0 + 1, Y0), (X1 - 1, Y0), (X1, Y0 + 1), (X1, Y1 - 1),
           (X1 - 1, Y1), (X0 + 1, Y1), (X0, Y1 - 1), (X0, Y0 + 1)]
for a, b in zip(corners, corners[1:] + corners[:1]):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(V(*a))
    s.SetEnd(V(*b))
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(mm(0.1))
    board.Add(s)

for layer in LAYERS:
    z = pcbnew.ZONE(board)
    z.SetLayer(layer)
    z.SetNet(nets["GND"])
    z.SetLocalClearance(mm(0.25))
    z.SetMinThickness(mm(0.25))
    outline = z.Outline()
    outline.NewOutline()
    for x, y in corners:
        outline.Append(mm(x), mm(y))
    board.Add(z)


def text(s, x, y, layer=pcbnew.F_SilkS, size=0.8, rot=0):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(s)
    t.SetPosition(V(x, y))
    t.SetLayer(layer)
    t.SetTextSize(V(size, size))
    t.SetTextThickness(mm(0.13))
    t.SetTextAngle(pcbnew.EDA_ANGLE(rot, pcbnew.DEGREES_T))
    t.SetMirrored(layer == pcbnew.B_SilkS)
    board.Add(t)


text("PANA-XIAO v1", 5.4, 6.2, pcbnew.B_SilkS)
text("RESET", 3.6, 4.7, pcbnew.B_SilkS)
text("CN-CNT PIN4 = 12V : N.C.", -3, -6.0, pcbnew.B_SilkS)
for n, label in enumerate(("5V", "TX", "RX", "NC", "G")):
    text(label, -17.4, -4 + 2 * n, pcbnew.B_SilkS, 0.8)

pcbnew.ZONE_FILLER(board).Fill(board.Zones())
pcbnew.SaveBoard(OUT, board)

# ---------------- netlist check ----------------
want = {
    "AC_5V": {"J1.1", "D1.2"},
    "AC_TX": {"J1.2", "Q1.3", "R1.1"},
    "AC_RX": {"J1.3", "Q2.3", "R3.1"},
    "ESP_RX": {"U1.6", "Q1.2", "R2.1"},
    "ESP_TX": {"U1.5", "Q2.2", "R4.1"},
    "BTN": {"U1.11", "SW1.1"},
    "+5V": {"U1.14", "D1.1", "C1.1", "R1.2", "R3.2"},
    "+3V3": {"U1.12", "Q1.1", "Q2.1", "R2.2", "R4.2"},
    "GND": {"U1.13", "J1.5", "C1.2", "SW1.2"},
}
got = {}
for p in pads:
    if p.GetNetname():
        got.setdefault(p.GetNetname(), set()).add(f"{p.GetParentFootprint().GetReference()}.{p.GetNumber()}")
assert got == want, got
assert not any(p.GetNetname() for p in pads if p.GetParentFootprint().GetReference() == "J1" and p.GetNumber() == "4")
print(f"OK: {len(tracks)} segments, {len(vias)} vias, board {X1 - X0:.1f} x {Y1 - Y0:.1f} mm -> {OUT}")
