"""Camera lens, 12 elements, 5.944 to 17.832 mm, f/3.341 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d15, d20, d22, d26
    1: (5.722, 0.637, 6.115, 5.357, 1.969, 0.507933),
    2: (3.435, 2.924, 3.828, 2.939, 6.674, 0.514424),
    3: (0.5, 5.859, 0.893, 1.5, 11.048, 0.515357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000310989, -5.45204e-06, 3.83127e-08, -3.88721e-09),
    16: (0.0, -0.000194994, -4.16737e-06, 4.03009e-07, -1.22878e-08),
    21: (0.0, 0.000350328, 2.0476e-06, 3.61188e-07, 0.0),
    22: (0.0, 0.000613304, -1.91427e-06, 7.48724e-07, 0.0),
    23: (0.0, -0.000144805, 1.40616e-06, -6.15318e-09, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (351.165, 0.7, 1.7725),  # 1
        (6.797, 2.565, None),
        (INF, 6.546, 1.84666),
        (INF, d4, None),
        (40.391, 1.447, 1.497),  # 5
        (-15.211, 0.1, None),
        (12.74, 0.6, 1.84666),
        (7.254, 1.743, 1.883),
        (-294.605, d9, None),
        (-20.503, 0.6, 1.883),  # 10
        (13.04, 0.441, None),
        (-88.155, 1.315, 1.84666),
        (-5.268, 0.6, 1.883),
        (-3386.97, 0.3, None),
        (INF, d15, None),  # 15
        (17.803, 2.21, 1.58913),
        (-9.353, 0.1, None),
        (20.547, 2.283, 1.497),
        (-8.786, 0.6, 1.84666),
        (-46.224, d20, None),  # 20
        (30.062, 0.85, 1.6028),
        (7.837, d22, None),
        (164.68, 2.198, 1.6028),
        (-11.057, 3.401, None),
        (INF, 1.1, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369322B2/example-4")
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
