"""Zoom lens, 13 elements, 28.6 to 87 mm, f/2.9 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d16, d26
    1: (0.8, 15.3, 14.7, 43.17781),
    2: (10.4, 10.4, 10.3, 47.77969),
    3: (18.6, 6.5, 6.0, 51.99131),
    4: (29.2, 1.0, 0.8, 57.09159),
}


def rows(d6, d13, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (878.67, 3.0, 1.805),  # 1
        (53.0, 1.8, None),
        (54.94, 8.7, 1.786),
        (-295.19, 0.15, None),
        (49.87, 4.3, 1.835),  # 5
        (100.18, d6, None),
        (83.91, 2.0, 1.85),
        (17.34, 4.8, None),
        (-116.1, 2.0, 1.835),
        (33.18, 0.2, None),  # 10
        (25.25, 11.54, 1.728),
        (-17.23, 1.5, 1.835),
        (-826.07, d13, None),
        (INF, 1.0, None),
        (55.92, 2.23, 1.667),  # 15
        (1165.66, d16, None),
        (28.44, 4.79, 1.613),
        (-41.59, 0.79, None),
        (-28.11, 12.0, 1.593),
        (38.61, 2.68, None),  # 20
        (-145.85, 3.0, 1.835),
        (-31.12, 0.2, None),
        (51.53, 5.97, 1.573),
        (-23.68, 0.99, None),
        (-21.43, 1.6, 1.805),  # 25
        (-993.13, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256381A/table-i")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
