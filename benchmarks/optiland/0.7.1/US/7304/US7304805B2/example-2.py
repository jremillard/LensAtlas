"""Zoom lens, 19 elements, 17.56 to 82.49 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.88  # no value depends on it

POSITIONS = {  # d6, d14, d15, d21, d26, d32
    1: (1.89, 14.88, 2.78, 1.6, 9.28, 38.999321),
    2: (7.65, 11.79, 1.82, 3.39, 7.49, 42.195822),
    3: (29.68, 1.5, 2.67, 9.15, 1.73, 51.216824),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (-0.254953, 4.989677e-06, 3.273619e-09, 1.796941e-11, -4.812577e-13),
}  # fmt: skip


def rows(d6, d14, d15, d21, d26, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (92.052, 1.4, 1.84666),  # 1
        (41.809, 1.82, 1.55324),
        (54.035, 5.82, 1.62299),
        (475.253, 0.12, None),
        (38.654, 5.71, 1.713),  # 5
        (121.921, d6, None),
        (94.474, 1.2, 1.7725),
        (9.872, 5.2, None),
        (-133.983, 1.0, 1.883),
        (24.224, 0.15, None),  # 10
        (15.495, 3.86, 1.80518),
        (-66.847, 0.23, None),
        (-46.913, 1.0, 1.67003),
        (34.072, d14, None),
        (INF, d15, None),  # 15
        (73.554, 0.8, 1.713),
        (12.985, 3.48, 1.48749),
        (-39.745, 0.15, None),
        (21.854, 4.81, 1.48749),
        (-12.728, 0.9, 1.69895),  # 20
        (-18.228, d21, None),
        (-66.696, 3.59, 1.80518),
        (-17.045, 0.8, 1.744),
        (74.452, 1.4, None),
        (-18.452, 1.2, 1.60311),  # 25
        (-36.139, d26, None),
        (93.46, 5.63, 1.58313),
        (-21.965, 0.22, None),
        (-113.18, 6.54, 1.48749),
        (-24.445, 2.0, 1.55324),  # 30
        (-14.863, 1.3, 1.84666),
        (-36.128, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7304805B2/example-2")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
