"""Zoom lens, 9 elements, 28.9 to 101.49 mm, f/4.06 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d16, d20
    1: (2.33, 19.16, 3.92, 43.76502),
    2: (14.3, 8.93, 2.34, 57.58781),
    3: (28.36, 1.5, 1.26, 68.46852),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.606e-06, -1.962e-09, -1.383e-11, 2.549e-14),
    18: (0.0, 4.417e-05, 1.414e-08, 1.06e-11, 0.0),
}  # fmt: skip


def rows(d4, d10, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (45.0, 1.5, 1.84665),  # 1
        (32.33, 0.29, None),
        (33.32, 7.4, 1.71299),
        (319.48, d4, None),
        (66.32, 1.1, 1.69679),  # 5
        (12.77, 5.92, None),
        (-46.98, 1.0, 1.69679),
        (28.07, 0.12, None),
        (21.09, 2.7, 1.84665),
        (85.54, d10, None),  # 10
        (INF, 0.4, None),
        (18.74, 3.3, 1.60311),
        (-34.45, 1.25, None),
        (-25.89, 1.0, 1.84665),
        (-234.67, 8.02, None),  # 15
        (INF, d16, None),
        (28.6, 4.1, 1.6779),
        (-34.68, 0.12, None),
        (-92.58, 1.2, 1.77249),
        (44.71, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5859729A/numerical-example-5")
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
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
