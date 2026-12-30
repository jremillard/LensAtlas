"""Zoom lens, 5 elements, 39 to 78 mm, f/4.1 to 8.2. Optiland 0.7.1.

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

POSITIONS = {  # d7, d11
    1: (11.6, 12.09639),
    2: (7.34, 23.35534),
    3: (1.88, 52.15292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.6309, -0.0003043, -4.079e-06, -9.347e-09, -1.064e-11),
    4: (-0.7856, -0.0001649, -3.011e-06, 2.809e-08, 1.755e-10),
    8: (-0.7009, 4.087e-05, 4.031e-07, -3.068e-09, 3.344e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-330.236, 1.5, 1.6175),  # 1
        (44.061, 0.3, None),
        (20.849, 3.2, 1.58518),
        (17.251, 2.35, None),
        (71.943, 3.2, 1.5186),  # 5
        (-10.925, 2.2, None),
        (INF, d7, None),
        (-38.225, 2.3, 1.58518),
        (-20.408, 4.25, None),
        (-11.063, 1.5, 1.717),  # 10
        (-56.855, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5663837A/lens-table-5")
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
