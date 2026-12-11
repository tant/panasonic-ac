#!/usr/bin/env python3
"""3D-printed enclosure for the PANA-XIAO board (units: mm).

    python case.py [assembled_board.step]

Writes base.stl, lid.stl, plunger.stl (all in print orientation) and case.step, and fails
if either shell overlaps any part of the assembled board.
"""
import os
import sys

from build123d import (Box, Cylinder, Pos, Rot, Compound, export_step, export_stl,
                       import_step)

HERE = os.path.dirname(os.path.abspath(__file__))
ASM = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "asm.step")

# measured from the assembled board: x right = USB, y up, z = 0 at board underside
WALL, FLOOR, TOP = 2.0, 1.4, 1.4
CX0, CX1, CY = -22.9, 12.3, 10.5      # cavity
CZ0, CZ1 = -6.1, 8.6                  # 0.6 under the capacitor, 0.5 over the connector
SPLIT = 1.5                           # board top face
TONGUE, TONGUE_T, FIT = 2.5, 0.9, 0.15
SW = (-1.4, -4.6)                     # reset button centre
USB_Z = 3.9                           # USB-C receptacle centre
SW_TOP = -1.69                        # tip of the switch actuator
PROUD = 1.0                           # how far the plunger stands out of the case


def block(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def ring(grow, z0, z1):
    """Rectangle around the cavity, grown outwards by `grow`."""
    return block(CX0 - grow, CX1 + grow, -CY - grow, CY + grow, z0, z1)


# base: floor, walls, an inner tongue for the lid, two board ledges
base = ring(WALL, CZ0 - FLOOR, SPLIT - TONGUE) + ring(TONGUE_T, SPLIT - TONGUE, SPLIT)
base -= ring(0, CZ0, SPLIT + 1)
for s in (1, -1):
    base += block(CX0, CX1, *sorted((s * 9.2, s * CY)), CZ0, 0)
    # snap ridge on the long sides
    base += block(-12, 6, *sorted((s * (CY + TONGUE_T), s * (CY + TONGUE_T + 0.35))), 0.0, 0.7)


def pin(r, z0, z1):
    """Cylinder on the switch axis."""
    return Pos(*SW, (z0 + z1) / 2) * Cylinder(r, z1 - z0)


# reset button: guide tube in the base and a loose plunger, kept in by its flange
base += pin(2.7, CZ0, -2.4)
base -= pin(2.1, CZ0, -2.3)
base -= pin(1.35, CZ0 - FLOOR - 1, CZ0 + 0.1)
plunger = pin(1.2, CZ0 - FLOOR - PROUD, SW_TOP - 0.1) + pin(1.9, CZ0, CZ0 + 0.8)

# lid: shell, outer skirt over the tongue, ribs holding the board down
lid = ring(WALL, SPLIT, CZ1 + TOP) - ring(0, SPLIT - 1, CZ1)
lid += ring(WALL, SPLIT - TONGUE, SPLIT) - ring(TONGUE_T + FIT, SPLIT - TONGUE - 1, SPLIT + 1)
for s in (1, -1):
    lid += block(CX0, CX1, *sorted((s * 9.4, s * CY)), SPLIT + 0.1, CZ1)
    lid -= block(-12.2, 6.2, *sorted((s * (CY + TONGUE_T), s * (CY + TONGUE_T + 0.55))), -0.1, 0.85)
lid -= block(CX0 - WALL - 1, CX0 + 0.5, -6.4, 6.4, SPLIT - TONGUE - 1, 8.5)  # AC cable plug
lid -= block(CX1 - 0.5, CX1 + WALL + 1, -6.2, 6.2, USB_Z - 3.5, USB_Z + 3.5)  # USB-C plug
lid -= block(-9.7, -7.7, 9.0, CY + WALL + 1, SPLIT - TONGUE - 1, 6.0)  # antenna lead, beside the U.FL socket
base -= block(CX0 - WALL - 1, CX0 + 0.5, -6.4, 6.4, SPLIT - TONGUE, SPLIT + 1)

# direct children keep their placement; nested leaves would not
parts = import_step(ASM).children
for name, shell in (("base", base), ("lid", lid), ("plunger", plunger)):
    assert len(shell.solids()) == 1, f"{name}: {len(shell.solids())} separate bodies"
    for p in parts:
        for solid in p.solids():
            hit = shell & solid
            vol = sum(s.volume for s in hit.solids()) if hit else 0
            assert vol < 0.01, f"{name} overlaps {p.label}: {vol:.2f} mm3 at {hit.bounding_box()}"
assert sum(s.volume for s in (base & lid).solids()) < 0.01 if base & lid else True, "shells overlap"

export_stl(Pos(0, 0, -(CZ0 - FLOOR)) * base, os.path.join(HERE, "base.stl"))
export_stl(Pos(0, 0, CZ1 + TOP) * (Rot(180, 0, 0) * lid), os.path.join(HERE, "lid.stl"))
assert not (base & plunger) or sum(s.volume for s in (base & plunger).solids()) < 0.01, "plunger binds"
export_stl(Pos(-SW[0], -SW[1], -(CZ0 - FLOOR - PROUD)) * plunger, os.path.join(HERE, "plunger.stl"))
export_step(Compound(children=[base, lid, plunger]), os.path.join(HERE, "case.step"))
bb = Compound(children=[base, lid, plunger]).bounding_box()
print(f"OK: {len(parts)} parts clear, outer size {bb.size.X:.1f} x {bb.size.Y:.1f} x {bb.size.Z:.1f} mm")
