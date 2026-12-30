"""Endoscope objective, 9 elements, 1 mm, f/3.57, two focus positions. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d18
    1: (0.48, 1.75, 4.77),
    2: (1.25, 0.99, 4.69),
}


def rows(d7, d9, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.52, 1.883),  # 1
        (1.77, 1.85, None),
        (INF, 0.59, 1.521),
        (INF, 1.12, None),
        (-8.674, 0.52, 1.883),  # 5
        (2.018, 1.71, 1.84666),
        (INF, d7, None),
        (2.127, 0.88, 1.48749),
        (2.212, d9, None),
        (INF, 0.07, None),  # 10
        (4.378, 1.15, 1.63854),
        (-1.665, 0.44, 1.883),
        (-9.226, 0.04, None),
        (197.416, 0.81, 1.69895),
        (-3.827, 0.04, None),  # 15
        (8.514, 0.99, 1.48749),
        (-4.078, 0.44, 1.95906),
        (-10.722, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11733505B2/example-3")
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
