"""Zoom lens, 6 elements, 77.25 to 145 mm, f/3.4 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13
    1: (62.39, 67.64578),
    2: (28.17, 84.23126),
    3: (1.88, 108.1505),
}


def rows(d4, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-246.583, 3.0, 1.806),  # 1
        (47.217, 2.199, None),
        (49.87, 4.11, 1.728),
        (295.575, d4, None),
        (46.962, 6.376, 1.658),  # 5
        (-299.223, 0.2, None),
        (32.687, 6.539, 1.72),
        (98.647, 4.738, None),
        (INF, 2.5, 1.805),
        (23.887, 4.0, None),  # 10
        (INF, 26.177, None),
        (91.566, 3.0, 1.603),
        (-276.325, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4304466A/table-vi")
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
