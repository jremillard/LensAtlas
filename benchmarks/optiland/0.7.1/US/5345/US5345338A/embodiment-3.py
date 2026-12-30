"""Zoom lens of a copying machine, 183.7 to 208 mm, 0.5 to 2 times, 5 lenses. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11
    1: (25.75, 5.28, 12.37, 253.84),
    2: (7.01, 4.84, 5.65, 323.35),
    3: (1.0, 4.7, 3.5, 395.21),
    4: (3.25, 4.57, 9.88, 458.77),
    5: (10.3, 4.17, 29.81, 502.48),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-150.0, 3.5, 1.5182),  # 1
        (-547.05, d2, None),
        (43.3, 8.2, 1.691),
        (104.81, d4, None),
        (-141.44, 2.5, 1.5927),  # 5
        (42.07, 3.94, None),
        (INF, 0.5, None),
        (79.55, 4.5, 1.7435),
        (-95.7, d9, None),
        (202.33, 3.5, 1.5168),  # 10
        (101.65, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-3")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
