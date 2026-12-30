"""Zoom lens, 5 elements, 3.6 to 10.2 mm, f/3 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (13.523, 0.189, 0.810723),
    2: (3.345, 3.104, 0.8121379),
    3: (0.1, 5.781, 0.8106324),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00238, -7.71e-05, 1.18e-06, -7.31e-09),
    2: (0.0, 0.00573, 2.1e-05, -9.98e-06, 1.76e-07),
    3: (0.0, 0.00221, -9e-05, 1.9e-06, -6.81e-08),
    7: (0.0, 0.00864, 2.59e-05, -0.00121, 0.000407),
    8: (0.0, 0.0411, -0.00462, -0.000537, 0.000475),
    9: (0.0, 0.0278, -0.000852, 0.000157, 6.11e-05),
    10: (0.0, 0.00186, 0.000151, -2.55e-06, 1.49e-08),
    11: (0.0, 0.00902, -0.00263, 0.000635, -3.99e-05),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-26.958, 2.028, 1.53048),  # 1
        (6.919, 1.113, None),
        (5.459, 2.651, 1.5834),
        (7.046, d4, None),
        (INF, 0.0, None),  # 5
        (2.773, 1.439, 1.53048),
        (-5.059, 0.5, None),
        (-2.31, 1.306, 1.5834),
        (-15.521, d9, None),
        (6.186, 3.495, 1.53048),  # 10
        (32.775, 0.882, None),
        (INF, 1.0, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7145732B2/example-7")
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
