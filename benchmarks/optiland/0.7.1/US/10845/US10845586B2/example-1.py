"""Endoscope objective, 9 elements, 1.02 mm, f/3.57, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.051  # no value depends on it

POSITIONS = {  # d8, d11
    1: (0.45, 0.97),
    2: (1.24, 0.18),
}


def rows(d8, d11):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (INF, 0.53, 1.883),  # 1
        (1.8, 1.65, None),
        (INF, 0.61, 1.521),
        (INF, 1.15, None),
        (-8.042, 0.45, 1.883),  # 5
        (2.669, 2.27, 1.84666),
        (INF, 0.05, None),
        (INF, d8, None),
        (2.185, 0.8, 1.48749),
        (2.272, 0.83, None),  # 10
        (INF, d11, None),
        (INF, 0.08, None),
        (4.335, 1.18, 1.6727),
        (-1.766, 0.45, 2.0033),
        (-8.149, 0.05, None),  # 15
        (-72.358, 0.83, 1.69895),
        (-3.415, 0.05, None),
        (8.082, 1.01, 1.48749),
        (-3.427, 0.45, 1.95906),
        (-11.59, 4.96, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845586B2/example-1")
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
