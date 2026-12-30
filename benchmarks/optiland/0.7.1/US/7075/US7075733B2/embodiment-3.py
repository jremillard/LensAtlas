"""Zoom lens, 7 elements, 8.1 to 15.7 mm, f/2.82 to 3.31. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d13, d15
    1: (11.24, 6.06, 4.23, 3.13686),
    2: (6.86, 11.36, 3.29, 3.144486),
    3: (3.0, 18.68, 2.2, 3.138993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000352168, 2.27503e-06, 1.69721e-07, 4.03257e-09),
    6: (-1.65377, 0.000570807, 1.04001e-07, 4.58874e-08, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (28.426, 2.5, 1.712995),  # 1
        (5.374, 2.97, None),
        (25.82, 1.7, 1.84666),
        (337.253, d4, None),
        (INF, 1.03, None),  # 5
        (6.361, 2.79, 1.73077),
        (58.02, 0.73, 1.698947),
        (5.84, 0.87, None),
        (20.744, 0.73, 1.84666),
        (8.821, 2.65, 1.696797),  # 10
        (-16.616, d11, None),
        (20.287, 2.21, 1.644757),
        (-2587.247, d13, None),
        (INF, 2.0, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075733B2/embodiment-3")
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
