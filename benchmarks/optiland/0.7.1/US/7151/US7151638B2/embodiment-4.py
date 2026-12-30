"""Zoom lens, 10 elements, 4.741 to 21.624 mm, f/3.42 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d20
    1: (0.6, 6.288, 3.888, 2.0, 3.44, 0.7998599),
    2: (6.16, 2.111, 3.173, 7.785, 2.547, 0.7996195),
    3: (15.04, 1.2, 1.0, 11.065, 2.351, 0.7999339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -8.08791e-05, -2.03124e-06, 6.26638e-09, -6.12352e-11),
    10: (0.0, -0.000752609, -1.24401e-05, -9.65466e-07, -8.33332e-08),
    12: (0.0, -0.000707947, -1.16179e-06, 6.72505e-08, -2.53913e-08),
    13: (0.0, 0.000343658, -1.44022e-06, -1.33484e-07, -1.40822e-08),
    17: (0.0, -4.7541e-05, 1.15429e-05, -4.87258e-07, 9.54084e-09),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (96.656, 0.9, 1.84666),  # 1
        (29.314, 2.72, 1.7725),
        (-219.341, 0.1, None),
        (20.153, 1.8, 1.7725),
        (33.538, d5, None),  # 5
        (18.011, 0.84, 1.835),
        (3.936, 2.07, None),
        (74.837, 1.95, 1.84666),
        (-9.146, 0.74, 1.8042),
        (759.807, d10, None),  # 10
        (INF, d11, None),
        (8.333, 3.34, 1.58913),
        (-8.827, 0.1, None),
        (12.236, 2.45, 1.755),
        (-7.054, 0.8, 1.69895),  # 15
        (4.892, d16, None),
        (10.651, 1.83, 1.58913),
        (-261.223, d18, None),
        (INF, 0.9, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7151638B2/embodiment-4")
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
