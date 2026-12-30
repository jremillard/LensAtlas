"""Zoom lens, 5 elements, 14.3 to 23 mm, f/3.5 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.72  # no value depends on it

POSITIONS = {  # d2, d9, d11
    1: (15.516, 0.01, 13.14711),
    2: (10.261, 1.575, 13.14706),
    3: (3.0, 5.053, 13.14694),
}


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (54.228, 1.6, 1.58913),  # 1
        (12.705, d2, None),
        (INF, 1.1, None),
        (11.002, 2.7, 1.834),
        (-28.808, 2.0, None),  # 5
        (-9.393, 2.4, 1.80518),
        (11.79, 1.1, None),
        (49.261, 3.0, 1.7545),
        (-9.078, d9, None),
        (INF, 8.0, 1.5168),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4993814A/embodiment-17")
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
