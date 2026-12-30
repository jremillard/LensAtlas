"""Zoom lens, 6 elements, 4.401 to 12.8 mm, f/2.92 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (24.3, 1.5, 2.91),
    2: (9.63, 5.76, 2.69),
    3: (2.0, 14.17, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.59, -1.00944e-05, 1.47776e-09, 1.53887e-08, -1.91708e-10),
    6: (0.0, -0.000283702, 3.75075e-07, -9.53163e-07, 3.40481e-09),
    10: (-2.651, 5.36943e-09, -1.9744e-11, -1.52527e-09, -1.68233e-15),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (36.437, 0.9, 1.6935),  # 1
        (6.102, 4.45, None),
        (10.424, 2.5, 1.84666),
        (14.41, d4, None),
        (INF, 0.8, None),  # 5
        (5.672, 2.38, 1.7725),
        (14.357, 1.96, 1.84666),
        (4.57, 2.33, None),
        (9.382, 2.78, 1.497),
        (-12.963, d10, None),  # 10
        (12.128, 2.3, 1.497),
        (-293675319.751, d12, None),
        (INF, 1.44, 1.54771),
        (INF, 0.8, None),
        (INF, 0.8, 1.51633),  # 15
        (INF, 1.2, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6862408B2/example-5")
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
