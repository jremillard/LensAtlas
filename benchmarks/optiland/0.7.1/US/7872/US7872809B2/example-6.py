"""Zoom lens, 6 elements, 5.905 to 11.496 mm, f/3.46 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (6.3, 6.45, 1.32),
    2: (3.66, 8.89, 1.03),
    3: (1.3, 12.18, 1.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.332, -0.00150043, -0.000160862, 3.25971e-06, 6.0512e-10),
    6: (-1.287, 0.00160279, 7.70238e-05, -8.90829e-06, 8.95272e-07),
    9: (0.0, 0.00347544, 0.000402997, 3.07449e-06, 2.96993e-08),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-125.182, 1.0, 1.8061),  # 1
        (3.312, 1.4, None),
        (7.062, 1.7, 1.84666),
        (36.331, d4, None),
        (INF, -0.2, None),  # 5
        (4.057, 2.3, 1.58313),
        (100.0, 0.8, 1.84666),
        (6.615, 2.4, 1.48749),
        (-13.364, d9, None),
        (50.0, 1.2, 1.48749),  # 10
        (-50.0, 0.8, None),
        (INF, 1.3, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7872809B2/example-6")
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
