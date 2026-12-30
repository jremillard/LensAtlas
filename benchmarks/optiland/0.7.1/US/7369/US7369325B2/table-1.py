"""Zoom lens, 11 elements, 6.78 to 64 mm, f/2.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d25
    1: (1.3689, 20.74526, 6.56962, 3.1, 1.073506),
    2: (25.19752, 5.2868, 10.33615, 6.59899, 1.073622),
    3: (29.72851, 0.82362, 21.76115, 2.39239, 1.073743),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.1663, 9.2905e-07, -4.8374e-08),
    13: (-1.919, -3.9289e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (149.3765, 1.2, 2.00069),  # 1
        (51.9182, 3.6, 1.49782),
        (-76.568, 0.1, None),
        (35.0375, 2.5, 1.795),
        (109.5761, d5, None),  # 5
        (-176.8587, 1.0, 1.76684),
        (6.7898, 2.5, None),
        (-21.5979, 1.0, 1.816),
        (55.7776, 0.3, None),
        (16.1058, 2.0, 1.808095),  # 10
        (-92.6325, d11, None),
        (INF, 0.5, None),
        (12.3441, 2.1, 1.58313),
        (-27.6923, 0.1, None),
        (5.7682, 2.8, 1.49782),  # 15
        (33.7455, 1.0, 1.85026),
        (4.9538, 1.1, None),
        (111.7796, 1.7, 1.49782),
        (-19.4238, d19, None),
        (11.9959, 1.7, 1.49782),  # 20
        (37.1807, d21, None),
        (INF, 1.65, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369325B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
