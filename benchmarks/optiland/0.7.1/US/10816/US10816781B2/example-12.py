"""Zoom lens, 14 elements, 7.7 to 494.9 mm, f/3.22 to 6.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d13, d14, d21, d23, d26, d28
    1: (1.142, 47.825, 19.286, 9.849, 4.297, 12.363, 2.034219),
    2: (93.043, 8.383, 5.941, 13.311, 12.205, 42.32, 2.043499),
    3: (145.113, 0.839, 3.798, 7.613, 60.368, 6.27, 2.036004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.1197, -1.82e-05, -3.63e-07, 4.88e-09, -3.46e-11),
    15: (-0.4028, -8.98e-06, 0.0, 0.0, 0.0),
    16: (0.0, 6.74e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d13, d14, d21, d23, d26, d28):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (244.999, 3.323, 1.8348),  # 1
        (108.306, 11.258, 1.437),
        (1072.209, 0.449, None),
        (121.893, 9.371, 1.437),
        (1373.087, 0.449, None),  # 5
        (122.768, 7.437, 1.497),
        (471.47, d7, None),
        (140.014, 2.284, 1.8514),
        (12.843, 9.76, None),
        (-22.876, 1.502, 1.883),  # 10
        (-813.948, 0.441, None),
        (78.912, 3.141, 1.946),
        (-58.918, d13, None),
        (INF, d14, None),
        (17.399, 4.436, 1.5533),  # 15
        (-136.593, 3.766, None),
        (26.925, 1.28, 1.9538),
        (15.999, 1.897, None),
        (33.038, 0.864, 1.9538),
        (22.735, 3.659, 1.497),  # 20
        (-52.794, d21, None),
        (332.698, 1.272, 1.4875),
        (50.549, d23, None),
        (40.201, 4.6, 1.4875),
        (-38.619, 1.687, 2.001),  # 25
        (-59.486, d26, None),
        (INF, 1.512, 1.5168),
        (INF, d28, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10816781B2/example-12")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
