"""Endoscope objective, 9 elements, 1.07 mm, f/3.57, two focus positions. Optiland 0.7.1.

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
    1: (0.47, 1.87, 4.89),
    2: (1.26, 1.08, 4.89),
}


def rows(d7, d9, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (INF, 0.53, 1.883),  # 1
        (1.883, 1.99, None),
        (INF, 0.61, 1.494),
        (INF, 0.5, None),
        (-13.349, 0.53, 1.883),  # 5
        (2.161, 3.13, 1.84666),
        (997.256, d7, None),
        (2.083, 0.82, 1.48749),
        (2.19, d9, None),
        (INF, 0.09, None),  # 10
        (4.05, 1.14, 1.63854),
        (-1.705, 0.46, 1.883),
        (INF, 0.71, 1.69895),
        (-3.657, 0.05, None),
        (7.396, 1.08, 1.48749),  # 15
        (-3.572, 0.53, 1.95906),
        (-6.112, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11815739B2/example-1")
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
