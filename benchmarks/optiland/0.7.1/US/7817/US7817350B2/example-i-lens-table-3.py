"""Zoom lens, 6 elements, 4.89 to 8.94 mm, f/3.33 to 4.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (14.99, 2.99, 5.710193),
    2: (6.53, 8.79, 5.206218),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.506216, -7.77575e-05, -3.72675e-06, -9.35176e-07, 4.83246e-08, -7.27227e-10),
    4: (0.19781, -9.96361e-05, 1.24089e-05, -1.05549e-07, -1.50045e-08, 3.50971e-10),
    6: (-0.334609, -5.57901e-05, -9.92799e-05, 6.44294e-05, -1.50265e-05, 1.22579e-06),
    9: (0.0, -8.27843e-05, -8.14616e-06, 0.0, 0.0, 0.0),
    12: (0.0, 0.000195523, -5.80844e-06, -1.06764e-06, 1.1529e-07, -3.18056e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (70.965, 1.0, 1.8047),  # 1
        (5.427, 1.81, None),
        (9.148, 1.86, 1.9972),
        (17.107, d4, None),
        (INF, 0.0, None),  # 5
        (4.114, 2.125, 1.8047),
        (-387.635, 0.4, 1.78472),
        (3.5, 0.43, None),
        (11.497, 1.4, 1.52996),
        (-13.861, d10, None),  # 10
        (22.41, 1.838, 1.66547),
        (-23.299, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7817350B2/example-i-lens-table-3")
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
print(json.dumps(out))
