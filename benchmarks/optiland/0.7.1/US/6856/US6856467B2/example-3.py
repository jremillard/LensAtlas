"""Zoom lens, 7 elements, 7.92 to 22.795 mm, f/2.6 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (18.98, 7.72, 3.51),
    2: (9.75, 13.27, 2.98),
    3: (1.7, 26.19, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.23, -0.000171927, -2.7278e-06, -1.7135e-09, -1.10011e-09),
    6: (-15.372, -2.98788e-05, 0.0, 0.0, 0.0),
    8: (-0.202, 7.5895e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (88.15, 1.0, 1.7432),  # 1
        (6.699, 3.4, None),
        (12.899, 2.0, 1.84666),
        (26.361, d4, None),
        (INF, 0.8, None),  # 5
        (28.208, 1.6, 1.60311),
        (-48.622, 0.1, None),
        (7.673, 2.8, 1.6968),
        (36.338, 1.24, 1.74077),
        (6.204, 1.25, None),  # 10
        (-272.994, 1.95, 1.497),
        (-12.449, d12, None),
        (17.529, 2.3, 1.48749),
        (181.45, d14, None),
        (INF, 1.3, 1.54771),  # 15
        (INF, 0.8, None),
        (INF, 0.75, 1.51633),
        (INF, 1.15, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6856467B2/example-3")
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
