"""Zoom lens, 13 elements, 4.31 to 42.08 mm, f/1.65 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d24
    1: (0.87, 20.58, 3.39, 3.45, 1.793645),
    2: (3.74, 17.71, 2.87, 3.97, 1.792267),
    3: (15.22, 6.22, 1.11, 5.73, 1.795484),
    4: (20.01, 1.44, 4.01, 2.84, 1.776616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.6008, 6.4435e-05, -1.6747e-06, 8.1563e-08, -1.3535e-09),
    20: (1.9847, -0.00014203, -3.8896e-08, -3.3482e-09, -9.6537e-10),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (46.469, 1.4, 1.84666),  # 1
        (24.226, 7.19, 1.48749),
        (-211.816, 0.2, None),
        (21.693, 3.76, 1.7725),
        (67.659, d5, None),  # 5
        (92.075, 0.6, 1.834),
        (5.742, 2.33, None),
        (-16.244, 0.5, 1.883),
        (34.235, 0.57, None),
        (14.795, 2.02, 1.84666),  # 10
        (-20.997, 0.5, 1.48749),
        (59.229, d12, None),
        (INF, 3.3, None),
        (12.258, 2.01, 1.8061),
        (147.057, 3.41, None),  # 15
        (19.465, 0.5, 1.84666),
        (6.946, 2.79, 1.48749),
        (-111.838, 1.22, None),
        (INF, d19, None),
        (13.361, 2.45, 1.7433),  # 20
        (-16.742, 0.5, 1.84666),
        (-118.449, d22, None),
        (INF, 3.6, 1.51633),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6606202B2/example-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
