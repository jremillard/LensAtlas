"""Zoom lens, 8 elements, 7.13 to 20.74 mm, f/2.06 to 2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d8, d14, d16, d18
    1: (0.6, 24.2, 6.19, 1.99, 1.993291),
    2: (4.87, 15.77, 7.49, 2.61, 1.997348),
    3: (7.82, 10.99, 8.23, 3.24, 1.995964),
    4: (12.98, 4.86, 9.58, 4.38, 1.985869),
    5: (16.82, 2.38, 11.17, 4.72, 1.984639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.58879, -0.00023434, -7.1248e-06, 1.9697e-07, -7.0817e-09),
    15: (0.76056, -7.745e-05, 1.6084e-07, -4.601e-09, 5.9585e-12),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (42.187, 3.59, 1.51633),  # 1
        (-270.444, d2, None),
        (47.518, 1.1, 1.7495),
        (12.465, 3.92, None),
        (-110.261, 1.0, 1.6935),  # 5
        (12.868, 1.92, None),
        (16.074, 2.52, 1.84666),
        (58.74, d8, None),
        (INF, 1.4, None),
        (9.555, 3.24, 1.883),  # 10
        (152.382, 0.2, None),
        (10.734, 2.33, 1.7433),
        (-21.53, 0.5, 1.84666),
        (5.998, d14, None),
        (14.605, 2.81, 1.8061),  # 15
        (-2569.904, d16, None),
        (INF, 3.39, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6456441B2/example-1")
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
