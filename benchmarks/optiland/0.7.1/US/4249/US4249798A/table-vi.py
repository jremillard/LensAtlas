"""Zoom lens, 8 elements, 1 to 2.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (3.5, 0.1, 1.11, 0.9517),
    2: (2.28, 0.09, 2.34, 0.964883),
    3: (1.31, 0.15, 3.25, 0.941681),
}


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (69.54, 0.16, 1.785),  # 1
        (-4.04, 0.01, None),
        (-5.56, 0.09, 1.673),
        (1.28, d4, None),
        (1.88, 0.23, 1.697),  # 5
        (-8.06, 0.01, None),
        (0.98, 0.19, 1.697),
        (-2.75, 0.05, 1.785),
        (8.89, d9, None),
        (14.46, 0.05, 1.558),  # 10
        (0.61, d11, None),
        (3.13, 0.26, 1.603),
        (-1.66, 0.02, None),
        (-1.42, 0.09, 1.785),
        (-2.16, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4249798A/table-vi")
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
