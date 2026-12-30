"""Wide-angle zoom lens for a video camera, 7 elements, 3 to 8.66 mm, f/2.091 to 3.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (13.07, 1.0, 0.7657884),
    2: (2.657, 5.166, 0.7596844),
    3: (1.699, 6.276, 0.755425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0004831, 1.833e-05, -8.488e-07, 3.646e-08),
    8: (0.0, -0.0006299, -1.691e-06, -1.255e-06, 5.644e-08),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (17.145, 1.0, 1.6779),  # 1
        (5.693, 1.3, None),
        (13.056, 0.8, 1.7725),
        (4.734, 2.13, None),
        (7.04, 2.0, 1.80518),  # 5
        (10.692, d6, None),
        (INF, 1.0, None),
        (6.267, 2.2, 1.60311),
        (-17.74, 0.1, None),
        (5.672, 2.4, 1.58913),  # 10
        (-16.316, 0.7, 1.74),
        (3.249, 0.43, None),
        (7.879, 1.4, 1.60342),
        (-33.197, d14, None),
        (INF, 4.5, 1.51633),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5552937A/table-13")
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
