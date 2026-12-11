#!/usr/bin/env python3
"""Make presentation copies of the board: one with 3D models, one with dimensions.

Run with KiCad's bundled Python:
    python3 render.py <XIAO step file> <JST step file> <output dir>
"""
import os
import sys

import pcbnew

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pana-xiao.kicad_pcb")
xiao_step, jst_step, out = sys.argv[1:4]
mm, V = pcbnew.FromMM, lambda x, y: pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y))


def add_model(fp, path, offset, rotate):
    m = pcbnew.FP_3DMODEL()
    m.m_Filename = path
    m.m_Offset = pcbnew.VECTOR3D(*offset)
    m.m_Rotation = pcbnew.VECTOR3D(*rotate)
    fp.Models().clear()
    fp.Models().push_back(m)


# 3D copy
board = pcbnew.LoadBoard(SRC)
for f in board.GetFootprints():
    if f.GetReference() == "U1":
        add_model(f, xiao_step, (-1.778, -6.1722, 0), (-90, 0, 0))
    elif f.GetReference() == "J1":
        add_model(f, jst_step, (4, -0.5, 3.25), (0, 0, 0))
pcbnew.SaveBoard(os.path.join(out, "full.kicad_pcb"), board)

# drawing copy: part outlines with references, plus main dimensions
board = pcbnew.LoadBoard(SRC)
OX, OY = 100.0, 80.0
for f in board.GetFootprints():
    ref = f.Reference()
    fab = pcbnew.B_Fab if f.IsFlipped() else pcbnew.F_Fab
    ref.SetVisible(True)
    ref.SetLayer(fab)
    # keep reference text clear of the pads
    dx, dy = {"J1": (-6.6, 4), "Q1": (-2.7, 0), "Q2": (-2.7, 0), "R1": (0, 1.8), "R2": (0, 1.8),
              "R3": (0, 1.8), "R4": (0, 1.8), "D1": (0, 1.7), "C1": (0, -4.4), "SW1": (0, 1.9)}.get(f.GetReference(), (0, 0))
    ref.SetPosition(f.GetPosition() + V(dx, dy))
    ref.SetTextSize(V(0.8, 0.8))
    ref.SetTextThickness(mm(0.12))
    ref.SetTextAngle(pcbnew.EDA_ANGLE(0, pcbnew.DEGREES_T))
    f.Move(V(OX, OY))
for d in board.GetDrawings():
    d.Move(V(OX, OY))

body = pcbnew.PCB_SHAPE(board)  # J1 housing outline
body.SetShape(pcbnew.SHAPE_T_RECT)
body.SetStart(V(-22.4 + OX, -6.35 + OY))
body.SetEnd(V(-10.68 + OX, 6.35 + OY))
body.SetLayer(pcbnew.F_Fab)
body.SetWidth(mm(0.1))
board.Add(body)


def dim(a, b, height):
    d = pcbnew.PCB_DIM_ALIGNED(board, pcbnew.PCB_DIM_ALIGNED_T)
    d.SetLayer(pcbnew.Dwgs_User)
    d.SetStart(V(a[0] + OX, a[1] + OY))
    d.SetEnd(V(b[0] + OX, b[1] + OY))
    d.SetHeight(mm(height))
    d.SetUnitsMode(pcbnew.DIM_UNITS_MODE_MM)
    d.SetPrecision(pcbnew.DIM_PRECISION_X_XX)
    d.SetTextSize(V(1, 1))
    d.SetTextThickness(mm(0.15))
    d.SetLineThickness(mm(0.1))
    d.SetArrowLength(mm(0.8))
    board.Add(d)
    d.Update()


dim((-22.6, -10.2), (10.8, -10.2), -3)   # board length
dim((10.8, -10.2), (10.8, 10.2), -7)   # board width
dim((7.62, -7.62), (7.62, 7.62), -6)     # XIAO row spacing
dim((5.08, 10.2), (7.62, 10.2), 2.5)     # XIAO pin pitch
dim((-22.6, 10.2), (-14.2, 10.2), 2.5)   # edge to J1 pin line
dim((-14.2, -4), (-14.2, 4), 3.8)      # J1 first to last pin
pcbnew.SaveBoard(os.path.join(out, "drawing.kicad_pcb"), board)
