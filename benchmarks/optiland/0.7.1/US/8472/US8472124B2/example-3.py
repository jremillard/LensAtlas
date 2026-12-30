"""Zoom lens, 10 elements, 4.79957 to 33.5925 mm, f/3.1675 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.24  # no value depends on it

POSITIONS = {  # d3, d8, d14, d16
    1: (0.4, 8.222, 2.60114, 3.27546),
    2: (5.7502, 3.56049, 7.58304, 3.28529),
    3: (12.0671, 0.7, 13.5331, 1.49568),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.2038e-05, 9.2429e-07, -6.6982e-10, 0.0),
    2: (0.0, -0.00014453, 3.0174e-06, -4.5448e-08, 0.0),
    3: (0.0, -4.0937e-05, 2.1932e-06, -1.4276e-08, 8.5105e-12),
    6: (33.6212, -0.0014314, -2.2132e-06, -9.1737e-06, 3.8832e-07),
    7: (0.0, 0.00036629, -0.00013701, 0.0, 0.0),
    8: (0.0, -0.0024362, 1.4641e-05, -2.5838e-06, 0.0),
    10: (0.0262, -0.0031344, -4.2912e-05, -3.7353e-05, -3.0172e-06),
    11: (-6.1008, -0.0031838, 7.6146e-05, -5.0105e-05, 0.0),
    17: (0.0, -0.001335, 3.3013e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (11.6138, 0.1, 1.63387),  # 1
        (8.3766, 3.2865, 1.53071),
        (84.2186, d3, None),
        (84.174, 0.7, 1.883),
        (4.1516, 1.9, None),  # 5
        (-38.7681, 1.0, 1.63387),
        (-4.9893, 0.8, 1.53071),
        (221.7501, d8, None),
        (INF, -0.3, None),
        (5.6005, 1.8029, 1.58313),  # 10
        (-6.6846, 0.1, None),
        (7.5088, 1.5987, 1.6968),
        (-10.4416, 0.3, 1.69895),
        (3.3324, d14, None),
        (-13.4131, 1.5, 1.53071),  # 15
        (-7.8791, d16, None),
        (17.893, 1.2, 1.53071),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5524, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8472124B2/example-3")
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
