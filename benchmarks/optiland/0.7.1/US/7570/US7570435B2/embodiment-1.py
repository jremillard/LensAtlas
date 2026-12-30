"""Zoom lens, 7 elements, 5.36 to 16.71 mm, f/2.98 to 5.66. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (14.79, 2.7, 6.1),
    2: (8.07, 9.09, 4.47),
    3: (2.37, 19.06, 2.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.3612, 7.17e-06, -3.185e-06, -1.903e-09, -1.34e-09, 0.0),
    4: (0.0, -9.258e-05, 1.154e-06, 0.0, 0.0, 0.0),
    6: (0.0, -0.0005397, -1.839e-05, 1.169e-07, -3.148e-08, 0.0),
    13: (0.0, 0.0004422, -5.274e-05, 6.216e-06, -3.426e-07, 7.09e-09),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (51.824, 1.1, 1.805),  # 1
        (6.287, 2.433, None),
        (12.887, 1.4, 2.4),
        (17.651, d4, None),
        (INF, 0.3, None),  # 5
        (4.617, 1.9, 1.805),
        (30.191, 0.5, 1.717),
        (4.069, 0.6, None),
        (19.289, 0.6, 1.62),
        (4.413, 1.2, 1.589),  # 10
        (-12.764, d11, None),
        (-237.873, 1.1, 1.665),
        (-15.297, d13, None),
        (INF, 0.9, 1.517),
        (INF, 0.87, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7570435B2/embodiment-1")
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
