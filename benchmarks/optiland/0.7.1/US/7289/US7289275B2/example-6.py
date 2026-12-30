"""Zoom lens, 7 elements, 5.56 to 21 mm, f/2.99 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (20.31, 3.99, 4.94, 0.499818),
    2: (3.26, 19.69, 3.99, 0.490482),
    3: (1.9, 24.2, 3.63, 0.511654),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.47717, 0.000818024, 3.91469e-06, -1.75977e-07, 4.03752e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (48.12, 1.55, 1.68343),  # 1
        (5.15, 2.92, None),
        (9.002, 1.65, 1.84666),
        (14.267, d4, None),
        (INF, 0.7, None),  # 5
        (24.053, 1.7, 1.696797),
        (-29.069, 0.1, None),
        (6.765, 3.25, 1.603112),
        (-11.281, 1.6, 1.8061),
        (5.998, 1.63, None),  # 10
        (189.465, 1.25, 1.772499),
        (-15.275, d12, None),
        (19.279, 1.5, 1.48749),
        (-35.146, d14, None),
        (INF, 0.81, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289275B2/example-6")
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
