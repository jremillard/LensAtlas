"""Zoom lens, 13 elements, 1 to 40 mm, f/2.22 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d15, d21, d23
    1: (0.40001, 15.68586, 4.6364, 0.42737),
    2: (14.20236, 1.8835, 0.8516, 4.21218),
    3: (15.68574, 0.40001, 1.93045, 3.13345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.2e-06, -1.52e-07, 9.54e-09, -1.7e-10),
    17: (0.0, 0.000534, -0.000368, 0.000136, 1.71e-05),
    18: (0.0, 0.00233, -0.000469, 0.000188, 1.04e-05),
    22: (0.0, -0.000542, 4.06e-05, -0.000181, 0.000109),
    23: (0.0, 0.00335, -7.96e-05, -0.000113, 9.91e-05),
}  # fmt: skip


def rows(d10, d15, d21, d23):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (43.1956, 1.1017, 1.58913),  # 1
        (40.001, 4.0001, None),
        (-457.8264, 1.5, 1.65844),
        (-56.269, 0.9, None),
        (14.2791, 0.9, 1.92286),  # 5
        (11.5003, 2.9194, 1.4565),
        (-21.2417, 0.4, 1.5168),
        (595.1446, 0.05, None),
        (12.172, 1.1456, 1.713),
        (14.6323, d10, None),  # 10
        (20.4083, 0.225, 1.883),
        (3.1099, 1.5, None),
        (-3.1147, 0.2, 1.7725),
        (3.5001, 0.722, 1.84666),
        (-27.8718, d15, None),  # 15
        (INF, 0.725, None),
        (5.674, 0.7, 1.58313),
        (-10.6219, 0.4, None),
        (8.3468, 1.0, 1.5168),
        (INF, 0.6362, 1.84666),  # 20
        (5.7586, d21, None),
        (4.4476, 0.757, 1.48749),
        (-6.2578, d23, None),
        (INF, 1.5937, 1.5168),
        (INF, 0.6, None),  # 25
        (INF, 0.215, 1.55232),
        (INF, 0.4, None),
        (INF, 0.375, 1.55671),
        (INF, 0.398199, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7623299B2/embodiment-2")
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
