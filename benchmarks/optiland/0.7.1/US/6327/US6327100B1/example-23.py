"""Zoom lens, 6 elements, 38.059 to 102.244 mm, f/4.6 to 11.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d13
    1: (0.25, 2.0, 1.31193, 11.69348, 9.198789),
    2: (2.29964, 2.80499, 1.35937, 4.49808, 33.175644),
    3: (0.25, 3.74053, 1.88227, 1.41266, 62.639614),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.1528e-05, 6.7714e-07, 1.8698e-08, -2.2979e-10),
    2: (0.0, 2.0922e-07, 8.0082e-07, 1.045e-08, -1.5194e-10),
    3: (0.0, 2.101e-05, 8.1352e-07, -1.7738e-08, 2.2732e-10),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, 9.0155e-05, 3.0648e-06, -1.7431e-07, 4.0297e-09),
    10: (0.4858, -4.0146e-06, 1.3249e-06, -4.9357e-08, 4.6993e-10),
    12: (0.0, 6.6916e-05, -4.4638e-07, 3.2423e-08, -1.2494e-10),
}  # fmt: skip


def rows(d2, d4, d6, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-14.006, 1.8, 1.755),  # 1
        (-22.9843, d2, None),
        (14.2132, 3.6, 1.51633),
        (-51.3575, d4, None),
        (-46.5658, 3.0, 1.80518),  # 5
        (-291.8552, d6, None),
        (INF, 0.1, None),
        (20.5143, 4.0, 1.497),
        (-264.7711, d9, None),
        (-19.2167, 2.55, 1.84666),  # 10
        (-14.1563, 1.5, None),
        (-9.9072, 1.2, 1.7725),
        (-52.5574, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-23")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
