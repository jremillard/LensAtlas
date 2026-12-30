"""Zoom lens, 14 elements, 36.2 to 151.5 mm, f/3.6 to 4.9. Optiland 0.7.1.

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

POSITIONS = {  # d5, d13, d23, d24, d27
    1: (2.51, 26.57, 0.71, 3.02, 50.46802),
    2: (20.43, 8.65, 8.95, 13.9, 50.51756),
    3: (28.08, 1.0, 8.95, 13.9, 50.56151),
}

ASPHERES = {  # surface: K, A4, A6
    6: (0.0, -2.133e-07, 5.057e-09),
    23: (0.0, 1.308e-05, 1.007e-08),
}  # fmt: skip


def rows(d5, d13, d23, d24, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (122.62, 2.29, 1.80518),  # 1
        (55.2, 8.86, 1.51633),
        (-145.97, 0.12, None),
        (43.08, 4.07, 1.60311),
        (141.28, d5, None),  # 5
        (973.31, 0.86, 1.883),
        (18.54, 4.3, None),
        (-46.41, 1.17, 1.883),
        (144.09, 0.02, None),
        (33.03, 4.57, 1.84666),  # 10
        (-39.32, 0.74, None),
        (-25.87, 1.17, 1.816),
        (-167.89, d13, None),
        (INF, 1.0, None),
        (62.9, 3.0, 1.6516),  # 15
        (-85.49, 0.1, None),
        (49.49, 3.0, 1.6968),
        (85.26, 0.1, None),
        (21.71, 10.85, 1.53358),
        (-93.41, 1.4, 1.84666),  # 20
        (21.03, 1.4, None),
        (127.73, 3.3, 1.60342),
        (-39.37, d23, None),
        (INF, d24, None),
        (-20.96, 1.1, 1.804),  # 25
        (90.07, 5.13, 1.744),
        (-21.26, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4865434A/example-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:5], first=1))
out["f_g2"] = focal_length(build(table[5:13], first=6))
out["f_g3"] = focal_length(build(table[14:23], first=15))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
