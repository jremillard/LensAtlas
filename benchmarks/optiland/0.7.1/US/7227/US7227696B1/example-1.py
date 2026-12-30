"""Zoom lens, 7 elements, 5.96 to 22.74 mm, f/2.83 to 5.67. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d13, d15
    1: (20.5, 7.62, 2.58, 0.897665),
    2: (5.43, 16.28, 2.53, 0.897928),
    3: (1.47, 24.93, 2.48, 0.898626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.1162, 0.000984449, -1.16189e-05, 1.96807e-07, -1.99226e-09),
    6: (-0.432438, 0.000201382, 5.92409e-06, 4.0466e-07, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (70.717, 1.6, 1.8596),  # 1
        (5.697, 1.8, None),
        (9.942, 2.15, 1.84666),
        (31.39, d4, None),
        (INF, -0.5, None),  # 5
        (4.649, 1.94, 1.80447),
        (13.609, 0.5, 1.72825),
        (3.922, 0.83, None),
        (10.518, 0.5, 2.0033),
        (5.308, 1.8, 1.772499),  # 10
        (-37.36, d11, None),
        (12.648, 1.5, 1.48749),
        (113.45, d13, None),
        (INF, 1.4, 1.51633),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227696B1/example-1")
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
