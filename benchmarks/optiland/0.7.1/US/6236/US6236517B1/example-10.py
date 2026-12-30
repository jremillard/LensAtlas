"""Zoom lens, 9 elements, 39.67 to 101.24 mm, f/4 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (0.9, 15.7, 3.713107),
    2: (12.13, 7.21, 21.93013),
    3: (21.64, 1.19, 46.26756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.03015, 8.045e-06, -1.134e-07, 1.843e-09, -1.305e-11),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (48.86, 1.2, 1.84665),  # 1
        (35.26, 0.3, None),
        (24.35, 2.8, 1.48749),
        (166.6, d4, None),
        (INF, 2.0, None),  # 5
        (-17.23, 1.2, 1.48749),
        (-168.98, 8.49, 1.80517),
        (-33.56, 4.74, None),
        (36.0, 1.1, 1.84665),
        (17.05, 5.3, 1.58312),  # 10
        (-30.35, d11, None),
        (-49.04, 3.4, 1.69894),
        (-25.21, 1.1, 1.58913),
        (85.79, 8.0, None),
        (-65.34, 1.5, 1.63853),  # 15
        (169.94, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236517B1/example-10")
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
