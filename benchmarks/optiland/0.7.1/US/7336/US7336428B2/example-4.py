"""Zoom lens, 8 elements, 4.46 to 18.274 mm, f/2.8 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (26.31, 5.71, 3.41),
    2: (10.64, 13.58, 2.53),
    3: (2.46, 26.94, 2.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.593, -5.21721e-05, 1.35472e-05, -1.60073e-07, 8.18893e-10),
    4: (-0.267, -0.000536622, 1.87785e-05, -2.34186e-07, 6.47476e-10),
    8: (-2.764, 3.65365e-05, 1.70796e-06, -1.47291e-07, 4.47653e-09),
    15: (31.103, -0.000588505, 5.86985e-06, -6.62903e-07, 3.27987e-09),
    16: (-3.969, -0.000653373, 9.42874e-05, -6.79301e-06, 1.91081e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (121.056, 1.43, 1.7725),  # 1
        (9.38, 2.15, None),
        (16.015, 1.44, 1.7433),
        (8.193, 2.98, None),
        (16.12, 2.94, 1.84666),  # 5
        (45.014, d6, None),
        (INF, 0.47, None),
        (14.773, 1.86, 1.7433),
        (-994.295, 0.33, None),
        (13.147, 2.82, 1.7725),  # 10
        (72.079, 2.42, 1.84666),
        (8.13, 0.66, None),
        (29.342, 1.71, 1.48749),
        (-16.09, d14, None),
        (25.866, 2.62, 1.497),  # 15
        (-21.997, d16, None),
        (INF, 0.76, 1.54771),
        (INF, 0.44, None),
        (INF, 0.4, 1.51633),
        (INF, 0.6, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7336428B2/example-4")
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
