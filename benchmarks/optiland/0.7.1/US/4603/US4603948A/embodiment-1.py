"""Zoom lens, 11 elements, 28.98 to 48.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (30.51, 37.67296),
    2: (13.88, 43.10594),
    3: (0.99, 50.1244),
}


def rows(d8, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (86.46, 4.3, 1.79952),  # 1
        (132.183, 0.1, None),
        (71.22, 2.3, 1.79952),
        (21.62, 10.16, None),
        (-134.878, 1.9, 1.61272),  # 5
        (35.017, 0.68, None),
        (31.687, 4.5, 1.8044),
        (863.805, d8, None),
        (105.586, 2.8, 1.6779),
        (-73.593, 2.7, None),  # 10
        (23.548, 3.11, 1.6779),
        (60.879, 0.1, None),
        (46.676, 3.24, 1.7432),
        (200.793, 2.36, None),
        (-52.334, 1.93, 1.7495),  # 15
        (35.412, 1.5, None),
        (136.095, 1.93, 1.80518),
        (30.396, 1.79, None),
        (-261.802, 2.5, 1.6779),
        (-34.223, 0.19, None),  # 20
        (-142.74, 3.18, 1.51633),
        (-25.703, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4603948A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
