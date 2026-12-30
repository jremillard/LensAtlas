"""Zoom lens, 7 elements, 5.8 to 14.5 mm, f/3.15 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.29  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (15.164, 2.79, 4.905, 1.932546),
    2: (6.403, 7.837, 4.859, 1.932435),
    3: (1.5, 17.561, 3.062, 1.932867),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.34743, -0.00024795, -1.39275e-06, -1.5318e-07, 2.75855e-09),
    5: (-0.61459, -0.000146495, 1.18096e-06, -1.63712e-07, 3.75701e-09),
    8: (-0.31246, -6.6353e-05, -2.44299e-06, 2.63958e-07, -1.0419e-08),
    13: (0.41267, -3.69517e-05, 4.47121e-06, -2.1608e-07, 3.96634e-09),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (16.073, 1.2, 1.773),  # 1
        (6.51, 3.26, None),
        (85.776, 1.2, 1.76215),
        (7.759, 1.19, None),
        (10.15, 3.61, 1.71468),  # 5
        (-775.059, d6, None),
        (INF, 1.0, None),
        (9.8, 4.0, 1.83364),
        (-15.342, 4.0, 1.847),
        (8.775, 0.55, None),  # 10
        (29.125, 1.61, 1.75217),
        (-14.404, d12, None),
        (19.576, 1.77, 1.487),
        (-139.674, d14, None),
        (INF, 3.25, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829102B2/embodiment-2")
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
