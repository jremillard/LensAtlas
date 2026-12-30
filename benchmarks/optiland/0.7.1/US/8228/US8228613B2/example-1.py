"""Projection zoom lens, 16 elements, 9.77 to 12.69 mm, f/1.7 to 1.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18  # not given in the patent
EPD = 0.49  # no value depends on it

POSITIONS = {  # d10, d14, d18, d28, d32
    1: (21.875, 8.987, 9.326, 0.5, 0.03237419),
    2: (16.217, 12.105, 5.917, 6.452, -0.008566518),
    3: (11.824, 15.909, 1.0, 11.96, -0.0465183),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 7.7658398e-06, -5.3631839e-09, 3.4952277e-12, -1.2921198e-15, 2.5463431e-19),
    2: (0.0, 3.9805157e-06, -3.6043609e-09, -2.3889191e-12, 2.6035371e-15, -6.432816e-19),
    9: (0.0, -2.576094e-05, 3.2744074e-08, -3.5095364e-11, 3.9581937e-14, -1.9128572e-17),
    10: (0.0, -2.8407899e-05, 3.1951856e-08, -1.8871314e-11, -2.7396853e-14, 6.4028294e-17),
}  # fmt: skip


def rows(d10, d14, d18, d28, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (249.4857, 5.8, 1.491),  # 1
        (54.3104, 16.311, None),
        (272.8409, 1.64, 1.79952),
        (22.7995, 13.698, None),
        (-52.632, 1.67, 1.48749),  # 5
        (47.3655, 4.683, None),
        (163.6437, 5.305, 1.834),
        (-78.1391, 2.233, None),
        (56.0901, 3.4, 1.491),
        (35.0287, d10, None),  # 10
        (49.1828, 4.921, 1.71472),
        (-124.4484, 0.419, None),
        (46.3317, 2.599, 1.74407),
        (111.3993, d14, None),
        (-127.5123, 1.4, 1.71334),  # 15
        (20.0425, 0.5, None),
        (20.4155, 6.103, 1.4873),
        (-85.8969, d18, None),
        (31.1272, 1.14, 1.80518),
        (21.9262, 1.322, None),  # 20
        (74.8072, 5.377, 1.48749),
        (-14.6213, 1.54, 1.834),
        (-76.5371, 1.638, None),
        (-46.6118, 1.54, 1.834),
        (81.651, 4.856, 1.497),  # 25
        (-28.7184, 0.2, None),
        (115.3236, 6.695, 1.497),
        (-25.5457, d28, None),
        (54.8801, 4.444, 1.80498),
        (-251.7329, 12.74, None),  # 30
        (INF, 25.5, 1.51633),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8228613B2/example-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
