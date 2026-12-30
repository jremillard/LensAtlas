"""Zoom lens, 7 elements, 7.72 to 25.5 mm, f/2.89 to 5.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (18.8461, 6.1501, 0.998569),
    2: (7.9006, 12.8069, 0.998468),
    3: (1.8325, 24.9968, 0.998316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2152, -0.00022326, -4.8222e-06, 4.4956e-08, -4.4353e-09),
    8: (-1.7578, -0.00018167, -8.7529e-06, -3.202e-08, -5.1852e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (200.0, 1.3, 1.7725),  # 1
        (6.0701, 2.0, None),
        (10.3134, 2.2, 1.79504),
        (32.0656, d4, None),
        (INF, 0.4, None),  # 5
        (7.1381, 2.2, 1.49782),
        (-72.5371, 0.1, None),
        (10.8934, 2.6, 1.6935),
        (-6.8548, 0.8, 1.654115),
        (5.3379, 0.95, None),  # 10
        (1831.2738, 1.3, 1.49782),
        (-25.0522, d12, None),
        (31.9868, 1.95, 1.51633),
        (-31.9868, 3.8, None),
        (INF, 2.0, 1.54437),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212349B2/example-2")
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
