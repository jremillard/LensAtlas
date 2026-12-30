"""Zoom lens, 18 elements, 16 to 192 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d15, d18, d32
    1: (8.287, 70.25, 2.201, 29.54932),
    2: (53.062, 14.815, 12.866, 29.56019),
    3: (74.968, 3.576, 2.198, 29.54819),
}


def rows(d8, d15, d18, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (432.916, 3.5, 1.78472),  # 1
        (133.442, 3.5, None),
        (163.874, 14.0, 1.48749),
        (-211.889, 0.2, None),
        (99.31, 14.0, 1.48749),  # 5
        (-1707.74, 0.2, None),
        (61.218, 8.0, 1.48749),
        (73.005, d8, None),
        (-111.268, 1.5, 1.63854),
        (40.356, 5.0, None),  # 10
        (502.478, 1.0, 1.63854),
        (30.754, 5.0, None),
        (-76.121, 0.8, 1.54771),
        (24.92, 3.5, 1.78472),
        (154.049, d15, None),  # 15
        (-38.093, 1.2, 1.51633),
        (30.077, 2.8, 1.53256),
        (INF, d18, None),
        (247.38, 3.1, 1.51633),
        (-58.53, 0.1, None),  # 20
        (92.912, 2.6, 1.51633),
        (-168.781, 1.132, None),
        (30.727, 16.0, 1.51633),
        (-26.889, 1.8, 1.788),
        (-93.127, 0.5, None),  # 25
        (29.94, 5.0, 1.51633),
        (77.872, 1.8, 1.80518),
        (20.027, 18.0, None),
        (65.428, 5.0, 1.51633),
        (-87.248, 0.5, None),  # 30
        (43.09, 3.0, 1.51633),
        (147.083, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4113356A/embodiment-9")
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
