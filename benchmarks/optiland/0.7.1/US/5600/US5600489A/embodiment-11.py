"""Zoom lens for a copying machine, 6 elements, 210 to 185 mm, f/6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d11, d13
    1: (1.76, 6.7, 2.71, 394.1684),
    2: (18.58, 6.1, 13.13, 248.149),
    3: (15.5, 6.5, 15.0, 522.1568),
}


def rows(d2, d8, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-154.63, 3.79, 1.5173),  # 1
        (-3587.83, d2, None),
        (53.61, 6.5, 1.713),
        (144.96, 0.5, None),
        (97.0, 5.0, 1.6228),  # 5
        (160.19, 3.5, None),
        (-183.91, 4.25, 1.5927),
        (45.17, d8, None),
        (INF, 0.0, None),
        (84.69, 6.5, 1.7725),  # 10
        (-131.92, d11, None),
        (146.76, 3.59, 1.5182),
        (78.09, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600489A/embodiment-11")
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
