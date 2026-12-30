"""Zoom lens for near objects at a fixed distance, 17 elements, 14.909 to 98.1 mm, f/2 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it
DISTANCE = 694.019  # of the object

POSITIONS = {  # d7, d14, d19, d24, d31
    1: (0.572, 40.529, 1.185, 15.094, 36.95),
    2: (8.493, 25.362, 11.26, 12.266, 36.95),
    3: (10.861, 20.494, 14.51, 11.516, 36.95),
    4: (14.926, 10.802, 22.121, 9.531, 36.95),
    5: (16.419, 6.55, 26.166, 8.244, 36.95),
    6: (16.353, 4.828, 30.807, 5.391, 36.95),
}


def rows(d7, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (INF, 2.0, 1.5168),  # 1
        (INF, 2.0, None),
        (44.103, 1.5, 1.80518),
        (27.3, 7.0, 1.6172),
        (116.689, 0.2, None),  # 5
        (31.925, 5.0, 1.51823),
        (95.252, d7, None),
        (39.841, 1.1, 1.717),
        (15.228, 4.5, None),
        (355.229, 1.1, 1.76684),  # 10
        (38.839, 3.1, None),
        (-51.546, 1.1, 1.6516),
        (24.5, 4.2, 1.79504),
        (-166.6, d14, None),
        (72.124, 2.7, 1.49782),  # 15
        (-28.0, 1.0, 1.80518),
        (-50.075, 0.2, None),
        (35.791, 2.6, 1.49782),
        (-103.661, d19, None),
        (-375.814, 2.5, 1.80518),  # 20
        (-19.8, 1.0, 1.6172),
        (45.255, 3.9, None),
        (-18.07, 1.0, 1.744),
        (472.498, d24, None),
        (-76.968, 3.5, 1.80454),  # 25
        (-27.107, 0.2, None),
        (513.798, 6.0, 1.49782),
        (-17.8, 1.2, 1.80518),
        (-42.575, 0.2, None),
        (39.374, 5.0, 1.49782),  # 30
        (-54.266, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978150A/embodiment-16")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["bf_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["bf_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["bf_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["bf_5"] = focus(lens)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["bf_6"] = focus(lens)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
