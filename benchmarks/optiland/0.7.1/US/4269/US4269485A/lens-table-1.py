"""Endoscope objective, 6 elements, 1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10
    1: (0.34, -0.000403),
    2: (1.888, 0.000892),
}


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (1.063, 0.426, 1.6968),  # 1
        (-0.6843, 0.128, 1.78472),
        (2.2051, 0.085, None),
        (1.9243, 0.128, 1.78472),
        (0.4255, 0.426, 1.6968),  # 5
        (-0.8834, d6, None),
        (INF, 0.213, 1.51633),
        (-2.1277, 0.043, None),
        (2.1277, 0.213, 1.51633),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4269485A/lens-table-1")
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
print(json.dumps(out))
