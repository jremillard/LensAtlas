"""Endoscope objective, 6 elements, 2.27 to 2.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d8, d11
    1: (0.827, 1.296, 2.594),
    2: (0.318, 0.392, 4.006),
}


def rows(d5, d8, d11):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (INF, 0.386, 1.883),  # 1
        (2.641, 0.868, 1.92286),
        (7.63, 0.157, None),
        (-55.408, 0.29, 1.84666),
        (9.391, d5, None),  # 5
        (INF, 0.058, None),
        (-1.799, 1.303, 1.7725),
        (-1.563, d8, None),
        (22.265, 0.482, 1.92286),
        (4.783, 1.321, 1.7725),  # 10
        (-3.791, d11, None),
        (INF, 1.5, 1.51633),
        (INF, 0.05, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7158314B2/embodiment-7")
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
