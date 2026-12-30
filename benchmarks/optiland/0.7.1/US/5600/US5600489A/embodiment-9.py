"""Zoom lens, 6 elements, 210 to 185 mm, f/6.4. Optiland 0.7.1.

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

POSITIONS = {  # d2, d6, d8, d11, d13
    1: (1.8, 3.3, 6.7, 2.94, 184.756533),
    2: (17.73, 3.65, 6.35, 12.92, 155.307384),
    3: (15.5, 3.5, 6.5, 15.0, 151.820576),
}


def rows(d2, d6, d8, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-147.26, 3.79, 1.5168),  # 1
        (-1684.49, d2, None),
        (53.49, 6.5, 1.713),
        (145.04, 0.5, None),
        (97.0, 5.0, 1.6204),  # 5
        (160.84, d6, None),
        (-194.71, 4.25, 1.5927),
        (44.91, d8, None),
        (INF, 0.0, None),
        (84.84, 6.5, 1.7725),  # 10
        (-134.57, d11, None),
        (153.06, 3.59, 1.5182),
        (79.88, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600489A/embodiment-9")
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
