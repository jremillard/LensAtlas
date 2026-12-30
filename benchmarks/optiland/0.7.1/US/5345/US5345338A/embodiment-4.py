"""Zoom lens of a copying machine, 186.8 to 211 mm, 0.5 to 2 times, 5 lenses. Optiland 0.7.1.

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
    1: (18.79, 6.64, 5.75, 264.35),
    2: (5.33, 5.93, 2.91, 330.93),
    3: (1.0, 5.7, 2.0, 402.55),
    4: (2.31, 5.7, 5.93, 469.42),
    5: (6.38, 5.7, 18.14, 521.22),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-133.12, 3.5, 1.5182),  # 1
        (-881.95, d2, None),
        (47.8, 6.3, 1.713),
        (204.01, d4, None),
        (-179.59, 4.5, 1.6398),  # 5
        (42.38, 4.2, None),
        (INF, 0.5, None),
        (74.51, 5.0, 1.7883),
        (-113.97, d9, None),
        (240.55, 3.0, 1.5168),  # 10
        (89.52, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5345338A/embodiment-4")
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
