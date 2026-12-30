"""Viewfinder, 4 elements, 52.09 to 50.35 mm. Optiland 0.7.1.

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

POSITIONS = {  # d7, d9
    1: (2.37, 2.25),
    2: (0.7, 4.0),
    3: (4.01, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (4.46726, -1.0147e-05, 2.02087e-09, -2.74473e-10, 2.55254e-13),
    8: (-10.3105, 3.28785e-05, -1.86356e-07, 5.74535e-10, -1.52724e-12),
    10: (-0.502569, 1.16932e-05, -1.38784e-08, 5.27327e-11, 1.05579e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (INF, 0.6, None),  # 1
        (INF, 1.0, 1.58306),
        (INF, 3.3, None),
        (INF, 82.84, 1.51633),
        (INF, 0.5, None),  # 5
        (INF, 1.75, 1.58306),
        (44.429, d7, None),
        (28.931, 4.5, 1.5247),
        (-47.741, d9, None),
        (19.186, 5.37, 1.5247),  # 10
        (-122.201, 3.02, None),
        (-314.833, 2.15, 1.64769),
        (15.281, 22.0, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8014074B2/example-3")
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
