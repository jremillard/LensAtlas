"""Zoom lens, 13 elements, 28.6 to 87 mm, f/2.9 to 4. Optiland 0.7.1.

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
    1: (0.84, 13.3, 17.2, 41.48637),
    2: (10.32, 9.14, 11.89, 46.66691),
    3: (18.36, 5.95, 7.03, 51.45095),
    4: (28.7, 1.78, 0.86, 57.41679),
}


def rows(d6, d13, d16, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (367.16, 3.0, 1.805),  # 1
        (53.15, 1.8, None),
        (54.36, 8.9, 1.7),
        (-220.65, 0.15, None),
        (46.3, 4.0, 1.834),  # 5
        (83.28, d6, None),
        (59.28, 2.0, 1.805),
        (16.09, 5.04, None),
        (-59.8, 2.0, 1.609),
        (28.34, 0.5, None),  # 10
        (23.44, 8.0, 1.699),
        (-17.37, 1.5, 1.804),
        (110.83, d13, None),
        (INF, 1.3, None),
        (63.48, 2.0, 1.834),  # 15
        (-659.47, d16, None),
        (32.68, 4.79, 1.661),
        (-42.95, 0.6, None),
        (-29.12, 12.32, 1.593),
        (43.26, 3.27, None),  # 20
        (-229.66, 3.8, 1.543),
        (-29.26, 0.2, None),
        (57.54, 7.65, 1.517),
        (-24.09, 1.54, None),
        (-21.66, 1.8, 1.847),  # 25
        (-68.41, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4256381A/table-iii")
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
