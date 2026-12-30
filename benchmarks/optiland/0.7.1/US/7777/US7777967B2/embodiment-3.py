"""Zoom lens, 11 elements, 5.95 to 28.09 mm, f/2.93 to 5.14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d17, d20, d24
    1: (31.85, 1.13, 1.28, 3.08, 1.009861),
    2: (10.9, 2.99, 1.2, 10.28, 1.005996),
    3: (1.2, 8.06, 1.91, 23.57, 1.010087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.77285e-06, 1.43266e-07, -7.41079e-10, -6.62589e-12),
    4: (0.0, -0.000190875, -1.0911e-06, 3.73807e-09, -2.32102e-10),
    10: (0.0, -7.78777e-05, -5.6615e-07, -6.41683e-09, -2.9796e-12),
    13: (0.0, 3.68142e-05, 7.08556e-07, -8.6064e-09, 2.25241e-09),
}  # fmt: skip


def rows(d6, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (15.381, 0.98, 1.835),  # 1
        (8.43, 5.86, None),
        (-343.182, 1.26, 1.7725),
        (10.06, 0.81, None),
        (16.785, 4.0, 1.84666),  # 5
        (101.924, d6, None),
        (12.095, 3.49, 1.72825),
        (8.247, 3.0, 1.48749),
        (-80.507, 0.18, None),
        (11.178, 2.23, 1.58913),  # 10
        (93.061, d11, None),
        (INF, 2.27, None),
        (500.0, 0.8, 1.607),
        (9.355, 5.26, None),
        (18.493, 3.25, 1.5168),  # 15
        (-7.018, 0.8, 1.835),
        (-38.189, d17, None),
        (17.292, 1.35, 1.48749),
        (21.364, 1.72, 1.84666),
        (120.421, d20, None),  # 20
        (INF, 0.93, 1.54892),
        (INF, 0.8, None),
        (INF, 0.5, 1.5),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7777967B2/embodiment-3")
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
