"""Zoom lens, 14 elements, 93.84 to 289.72 mm, f/4.68 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d19, d24
    1: (6.75, 33.56, 0.7, 23.55, 38.815659),
    2: (32.74, 17.34, 16.92, 15.37, 47.008749),
    3: (53.48, 5.14, 29.12, 1.09, 61.284512),
}


def rows(d6, d10, d14, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (391.425, 3.75, 1.51633),  # 1
        (-245.16, 0.15, None),
        (59.937, 2.4, 1.72825),
        (45.47, 0.1, 1.72104),
        (43.258, 7.25, 1.51633),  # 5
        (195.033, d6, None),
        (-77.525, 1.3, 1.806098),
        (29.09, 1.7, None),
        (32.99, 3.6, 1.805181),
        (359.854, d10, None),  # 10
        (INF, 8.0, None),
        (359.312, 1.3, 1.805181),
        (59.965, 4.7, 1.517417),
        (-37.847, d14, None),
        (238.772, 3.4, 1.51633),  # 15
        (-28.556, 1.3, 1.800999),
        (-167.645, 0.15, None),
        (46.89, 3.25, 1.582673),
        (-102.145, d19, None),
        (-182.411, 1.2, 1.712995),  # 20
        (36.059, 1.84, None),
        (-351.197, 1.2, 1.712995),
        (24.217, 3.1, 1.72825),
        (151.241, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7158320B2/embodiment-5")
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
