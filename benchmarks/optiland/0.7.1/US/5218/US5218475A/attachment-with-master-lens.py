"""Zoom lens, 11 elements, 6.18 to 116.4 mm, f/2.8 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.31  # no value depends on it

POSITIONS = {  # d6, d11, d16, d21
    1: (1.4, 30.989, 22.173, 17.07753),
    2: (20.233, 12.156, 11.743, 27.50727),
    3: (29.989, 2.4, 17.035, 22.21746),
}


def rows(d6, d11, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (47.4367, 1.4, 1.80518),  # 1
        (29.6084, 0.4, None),
        (30.1538, 8.6, 1.60311),
        (1058.1793, 0.2, None),
        (27.1343, 5.2, 1.497),  # 5
        (74.7297, d6, None),
        (163.2634, 1.0, 1.7859),
        (7.4338, 3.8, None),
        (-18.2307, 1.0, 1.6516),
        (8.1857, 4.0, 1.80518),  # 10
        (42.1155, d11, None),
        (INF, 1.2, None),
        (30.9708, 2.6, 1.60311),
        (-21.4345, 1.0, None),
        (-15.4357, 1.2, 1.80518),  # 15
        (-22.5564, d16, None),
        (-35.2138, 2.4, 1.60311),
        (-19.9338, 0.2, None),
        (20.6973, 5.4, 1.53172),
        (-15.2692, 1.2, 1.80518),  # 20
        (-67.7718, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218475A/attachment-with-master-lens")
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
