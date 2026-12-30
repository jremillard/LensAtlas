"""Zoom projection lens, 12 elements, 15.89 to 30.71 mm, f/2.29 to 3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d21, d23
    1: (1.04, 24.21, 34.0, 0.4941502),
    2: (4.75, 8.74, 45.76, 0.4843846),
    3: (1.03, 1.06, 57.15, 0.4788924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.3702, 4.32741e-05, -6.68948e-08, 6.87975e-10, -3.55397e-12, 1.18517e-14),
    9: (0.0, -8.05874e-06, -2.48952e-08, 5.0812e-11, -4.41644e-13, 0.0),
    16: (114.638, 2.88199e-05, 1.66005e-08, 4.17357e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (151.594, 2.54, 1.48749),  # 1
        (-499.017, d2, None),
        (30.039, 2.0, 1.80139),
        (12.514, 6.2, None),
        (-29.641, 6.99, 1.801),  # 5
        (24.636, 11.43, 1.7552),
        (-28.577, 1.53, None),
        (-14.973, 3.5, 1.80139),
        (-23.624, d9, None),
        (29.684, 4.91, 1.48749),  # 10
        (-113.199, 0.2, None),
        (37.486, 3.78, 1.497),
        (-363.941, 3.55, None),
        (-40.014, 4.44, 1.7725),
        (22.765, 4.79, 1.5067),  # 15
        (-167.955, 0.2, None),
        (35.39, 6.79, 1.48749),
        (-26.441, 1.19, None),
        (979.708, 1.2, 1.8042),
        (19.704, 7.71, 1.48749),  # 20
        (-45.079, d21, None),
        (INF, 3.0, 1.48736),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7495842B2/table-4")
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
