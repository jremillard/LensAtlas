"""Eyepiece, 5 elements, 63.235 mm. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d12
    1: (2.73, 3.75, 1.6),
    2: (5.74, 0.73, 1.6),
    3: (0.74, 5.62, 1.6),
}


def rows(d2, d6, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (-70.0, 0.8, 1.74077),  # 1
        (116.372, d2, None),
        (-100.0, 2.27, 1.883),
        (-33.3, 0.2, None),
        (47.48, 3.41, 1.8044),  # 5
        (-62.24, d6, None),
        (-69.147, 0.8, 1.78472),
        (82.0, 1.18, None),
        (INF, 81.09, 1.51633),
        (INF, 1.0, None),  # 10
        (78.0, 3.5, 1.80518),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4389097A/example-4")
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
