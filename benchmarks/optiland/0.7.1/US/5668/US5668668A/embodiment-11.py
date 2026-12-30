"""Zoom lens, 10 elements, 41 to 78 mm, f/4.1 to 6.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d18, d20
    1: (29.8535, 10.00955, 6.99989, 40.035918),
    2: (16.02182, 14.11697, 16.72415, 40.036305),
    3: (3.99996, 10.05648, 32.8065, 40.037049),
}


def rows(d6, d11, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (56.1797, 1.7, 1.6516),  # 1
        (19.0753, 9.0, None),
        (-102.6072, 1.2, 1.6968),
        (-402.8601, 0.5, None),
        (23.8515, 3.6, 1.69895),  # 5
        (30.4342, d6, None),
        (26.5142, 4.0, 1.6228),
        (-45.0, 1.0, 1.67163),
        (3813.9157, 1.0, None),
        (18.6686, 1.0, 1.90265),  # 10
        (15.1761, d11, None),
        (INF, 0.0, None),
        (15.9858, 4.0, 1.552),
        (138.2929, 1.5, None),
        (-153.5728, 6.0, 1.7495),  # 15
        (15.3828, 2.0, None),
        (27.3218, 4.5, 1.67003),
        (-89.4819, d18, None),
        (355.8035, 1.2526, 1.64),
        (124.5345, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-11")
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
