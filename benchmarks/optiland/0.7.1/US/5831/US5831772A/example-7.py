"""Zoom lens, 9 elements, 39.22 to 104.48 mm, f/3.8 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d17
    1: (3.0, 11.92, 7.111055),
    2: (8.07, 5.49, 25.56384),
    3: (16.62, 1.14, 47.873387),
}

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, -7.724e-06, 1.957e-08),
}  # fmt: skip


def rows(d4, d11, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (35.91, 1.5, 1.84666),  # 1
        (25.67, 0.5, None),
        (21.51, 2.5, 1.48749),
        (385.5, d4, None),
        (INF, 2.0, None),  # 5
        (-15.09, 1.2, 1.51633),
        (262.7, 6.4, 1.6398),
        (-21.33, 5.0, None),
        (73.52, 5.1, 1.58313),
        (-11.56, 1.1, 1.84666),  # 10
        (-19.76, d11, None),
        (-33.37, 2.3, 1.84666),
        (-20.92, 0.12, None),
        (-37.64, 1.4, 1.713),
        (283.02, 5.0, None),  # 15
        (-16.74, 1.7, 1.713),
        (-112.18, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5831772A/example-7")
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
