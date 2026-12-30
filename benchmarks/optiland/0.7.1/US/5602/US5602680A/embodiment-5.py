"""Zoom projection lens, 11 elements, 90 to 34.8 mm, f/11 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d20, d22
    1: (1.0, 32.9, 0.5904167),
    2: (12.02, 12.54, 0.5050192),
    3: (31.8, 0.41, 0.5952563),
}


def rows(d4, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-44.25, 1.2, 1.6968),  # 1
        (53.82, 1.6, 1.8074),
        (406.72, 0.45, None),
        (INF, d4, None),
        (70.06, 4.0, 1.5014),  # 5
        (-107.58, 0.3, None),
        (42.72, 3.3, 1.4866),
        (138.65, 0.1, None),
        (20.82, 7.5, 1.4861),
        (-209.39, 0.2, None),  # 10
        (19.18, 6.3, 1.4861),
        (-67.16, 3.32, 1.9225),
        (13.78, 2.73, None),
        (35.07, 7.0, 1.6165),
        (-13.24, 2.0, 1.9326),  # 15
        (-49.63, 6.5, None),
        (-17.31, 2.0, 1.755),
        (334.81, 1.65, None),
        (84.15, 6.0, 1.6734),
        (-41.77, d20, None),  # 20
        (INF, 3.0, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5602680A/embodiment-5")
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
