"""Endoscope objective, 9 elements, 1.06 mm, f/3.57, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.053  # no value depends on it

POSITIONS = {  # d7, d9, d17
    1: (0.96, 1.69, 4.72),
    2: (1.75, 0.9, 4.72),
}


def rows(d7, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.53, 1.883),  # 1
        (1.846, 0.74, None),
        (INF, 0.61, 1.494),
        (INF, 0.5, None),
        (-20.951, 0.53, 1.883),  # 5
        (1.917, 4.24, 1.84666),
        (32.435, d7, None),
        (2.166, 1.06, 1.48749),
        (2.283, d9, None),
        (INF, 0.09, None),  # 10
        (3.975, 1.14, 1.63854),
        (-1.625, 0.46, 1.883),
        (INF, 0.71, 1.69895),
        (-3.536, 0.05, None),
        (7.141, 1.08, 1.48749),  # 15
        (-4.085, 0.52, 1.95906),
        (-6.594, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11815739B2/example-2")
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
print(json.dumps(out))
