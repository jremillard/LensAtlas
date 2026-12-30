"""Projection zoom lens, 16 elements, 1 to 2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d25, d31
    1: (0.766, 2.529, 0.32, 0.022, -0.003848934),
    2: (0.401, 1.106, 1.128, 1.003, -0.01584363),
    3: (0.391, 0.036, 1.44, 1.771, -0.02746546),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.67166, -0.0274772, 0.423685, -0.268043, -0.02778, 0.0699783, 0.00516195, -0.0149718, -0.00349758, 0.00468938, -0.00057324),
    2: (-1.73118, -0.0221019, 0.376675, -0.229714, -0.0131976, 0.0207797, 0.0127402, 0.000229543, -0.00301162, 0.000342322, -1.90667e-05),
    16: (0.0, 0.0, -0.317938, 0.0, -0.328441, 0.0, -0.901064, 0.0, 1.68989, 0.0, 0.0),
    17: (0.0, 0.0, -0.146904, 0.0, -0.129239, 0.0, -0.467603, 0.0, 0.743656, 0.0, 0.0),
    26: (0.0, 0.0, -0.111954, 0.005113, 0.0439253, -0.00277527, -0.0119212, 0.0203275, -0.0137522, 0.0, 0.0),
    27: (0.0, 0.0, -0.10723, 0.0119766, 0.0358815, 0.00468661, -0.000328331, -0.0100365, 0.0023201, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d10, d13, d25, d31):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (-2.251, 0.227, 1.491),  # 1
        (-2.541, 0.076, None),
        (36.413, 0.087, 1.5891),
        (1.393, 0.495, None),
        (-3.633, 0.077, 1.618),  # 5
        (3.254, d6, None),
        (334.459, 0.215, 1.5814),
        (-3.487, 0.009, None),
        (2.938, 0.177, 1.7283),
        (9.538, d10, None),  # 10
        (2.991, 0.212, 1.6259),
        (-1.93, 0.058, 1.8052),
        (-4.048, d13, None),
        (-2.416, 0.052, 1.7292),
        (8.518, 0.146, None),  # 15
        (-1.321, 0.217, 1.5686),
        (-0.983, 0.009, None),
        (86.81, 0.059, 1.8044),
        (1.643, 0.328, 1.4388),
        (-1.379, 0.035, None),  # 20
        (-1.143, 0.07, 1.834),
        (5.074, 0.346, 1.497),
        (-1.551, 0.009, None),
        (7.698, 0.49, 1.4388),
        (-1.376, d25, None),  # 25
        (-8.834, 0.164, 1.491),
        (11.569, 0.009, None),
        (16.803, 0.223, 1.8052),
        (-4.089, 1.973, None),
        (INF, 1.691, 1.5163),  # 30
        (INF, d31, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223435B2/example-6")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
