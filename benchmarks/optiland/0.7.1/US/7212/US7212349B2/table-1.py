"""Zoom lens, 7 elements, 7.73 to 25.5 mm, f/2.83 to 5.56. Optiland 0.7.1.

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
    1: (19.1488, 6.0246, 1.829809),
    2: (8.1969, 12.6944, 1.829695),
    3: (2.1165, 24.9179, 1.829351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3367, -0.00014462, -1.6486e-06, -2.7927e-08, -6.7978e-10),
    6: (-0.5041, -1.0249e-05, -4.0729e-07, -2.4808e-08, -1.4698e-09),
    7: (36.1078, 6.137e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (199.9089, 1.5, 1.8047),  # 1
        (6.4325, 2.2, None),
        (11.3632, 2.2, 1.84666),
        (34.1057, d4, None),
        (INF, 0.4, None),  # 5
        (9.3771, 2.2, 1.589129),
        (-66.5953, 0.1, None),
        (8.0586, 2.6, 1.6968),
        (-12.6511, 0.8, 1.720467),
        (4.9389, 0.95, None),  # 10
        (129.8429, 1.3, 1.48749),
        (-26.0946, d12, None),
        (31.657, 1.95, 1.51633),
        (-31.657, 2.9565, None),
        (INF, 2.0, 1.54437),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7212349B2/table-1")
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
