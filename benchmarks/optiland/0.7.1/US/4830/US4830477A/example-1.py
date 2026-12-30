"""Zoom lens, 17 elements, 71.5 to 246 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d24, d27, d31
    1: (0.496, 45.511, 7.0, 26.311, 4.0, 32.554638),
    2: (26.42, 22.906, 3.682, 26.311, 4.0, 32.570382),
    3: (34.999, 1.456, 16.552, 26.311, 4.0, 32.590293),
    4: (34.999, 1.456, 2.275, 18.811, 25.778, 32.588176),
}


def rows(d6, d11, d14, d24, d27, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (110.51, 2.7, 1.76182),  # 1
        (70.06, 0.1, None),
        (71.1, 7.0, 1.43387),
        (-1092.86, 0.1, None),
        (64.71, 6.0, 1.48749),  # 5
        (-1456.43, d6, None),
        (712.07, 2.19, 1.816),
        (50.43, 4.3, None),
        (-45.41, 2.09, 1.7865),
        (47.68, 4.23, 1.84666),  # 10
        (-265.7, d11, None),
        (97.53, 6.0, 1.51742),
        (-35.61, 1.5, 1.69895),
        (-80.27, d14, None),
        (INF, 1.0, None),  # 15
        (119.52, 3.5, 1.5927),
        (-14115.43, 0.15, None),
        (68.95, 3.5, 1.56444),
        (120.41, 0.15, None),
        (37.32, 10.04, 1.51118),  # 20
        (-250.17, 9.78, 1.84666),
        (32.53, 5.07, None),
        (109.28, 3.0, 1.69895),
        (-71.94, d24, None),
        (-50.85, 3.5, 1.834),  # 25
        (-22.16, 1.0, 1.7725),
        (1071.61, d27, None),
        (-24.94, 1.83, 1.816),
        (-55.23, 0.15, None),
        (342.35, 5.0, 1.51118),  # 30
        (-33.51, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830477A/example-1")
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
