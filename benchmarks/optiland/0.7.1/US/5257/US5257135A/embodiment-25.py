"""Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d14, d16
    1: (0.5, 8.501, 7.0, 1.0, 43.43668),
    2: (12.466, 4.48, 4.0, 2.0, 52.95612),
    3: (25.977, 3.0, 1.0, 3.0, 59.93324),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.7046e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.259e-05, -4.8651e-07, -1.1668e-09, 1.0657e-11, 1.2705e-13),
    9: (0.0, 3.1512e-06, -1.0468e-08, -9.4901e-11, -6.6189e-13, -3.5532e-15),
    10: (0.0, 2.7826e-05, 1.005e-07, 7.5087e-10, 1.2803e-12, -3.7693e-14),
    11: (0.0, -2.765e-05, -2.2315e-07, -1.8441e-09, -4.3417e-12, 3.5357e-14),
    13: (0.0, -3.1806e-05, -1.2051e-07, -1.0561e-09, -1.427e-11, -1.1293e-13),
    14: (0.0, 2.2755e-05, 6.9468e-08, -1.0667e-09, -2.6522e-11, -2.3192e-13),
    15: (0.0, -3.133e-05, -1.1349e-07, -4.5684e-09, -1.1513e-11, 8.7211e-14),
}  # fmt: skip


def rows(d5, d11, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (80.496, 1.7, 1.84666),  # 1
        (51.0, 10.0, 1.67),
        (1996.645, 0.1, None),
        (31.282, 4.0, 1.7725),
        (33.687, d5, None),  # 5
        (25.225, 2.5, 1.7725),
        (11.185, 8.0, None),
        (-212.386, 2.0, 1.7725),
        (16.958, 1.482, None),
        (39.912, 2.0, 1.80518),  # 10
        (-182.946, d11, None),
        (INF, d12, None),
        (15.304, 8.0, 1.4931),
        (-19.147, d14, None),
        (34.724, 2.868, 1.84666),  # 15
        (19.097, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-25")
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
