"""Zoom lens, 4 elements, 1 to 2.65 mm, f/2.85 to 4.53. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d9, d11
    1: (4.48, 0.53, 0.731457),
    2: (0.83, 1.4, 0.727749),
    3: (0.44, 1.65, 0.723059),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.66705, 0.0647571, -0.00180043, -0.00771257, 0.00152496),
    8: (0.18795, -0.0378366, -0.042724, 0.0535924, -0.212822),
    9: (20.767, 0.246411, 0.170155, 1.20576, -3.19385),
}  # fmt: skip


def rows(d6, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (2.851, 0.27, 1.719995),  # 1
        (1.458, 0.45, None),
        (2.563, 0.21, 1.693501),
        (1.317, 0.51, None),
        (1.755, 0.4, 1.698947),  # 5
        (2.575, d6, None),
        (INF, 0.29, None),
        (1.072, 1.33, 1.583126),
        (4.825, d9, None),
        (INF, 0.83, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6934092B1/example-3")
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
