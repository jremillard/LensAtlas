"""Zoom lens, 8 elements, 4.3 to 12.273 mm, f/2.721 to 4.937. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d10, d16
    1: (1.1, 8.74, 2.3),
    2: (2.96, 3.133, 6.047),
    3: (1.096, 1.395, 9.649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (3.264297, 0.0002988993, 9.851433e-07, -1.952113e-08, 1.29708e-09, 0.0, 0.0, 0.0),
    4: (-0.09452414, 0.0001216176, 1.787719e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-34.01524, -0.001158674, -0.0001159193, -2.525073e-06, 8.456085e-07, 7.028339e-08, -3.470701e-09, 0.0),
    8: (83.18965, -0.002596123, -7.588712e-05, 7.099053e-06, 1.41999e-06, 0.0, 0.0, 0.0),
    12: (-0.8779749, 0.00204308, 7.878284e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-2.724983, -0.0003644963, -6.892097e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-3.041445, -0.0003942873, -6.020295e-05, -1.537556e-05, -3.842226e-06, 0.0, 0.0, 0.0),
    16: (1.194753, 0.003344424, 0.0008763346, 4.251334e-05, -3.70597e-06, -4.65601e-06, -1.740505e-06, 1.953234e-06),
    18: (-0.2499241, -0.0005758253, -2.173904e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d10, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (61.303, 0.75, 1.72),  # 1
        (12.139, 1.0, None),
        (20.912, 1.5, 1.62004),
        (28.372, 1.5, None),
        (INF, 7.5, 1.713),  # 5
        (INF, d6, None),
        (15.778, 1.15, 1.585),
        (-28.227, 0.46, None),
        (-5.584, 0.58, 1.48749),
        (14.827, d10, None),  # 10
        (INF, 0.13, None),
        (3.056, 1.84, 1.497),
        (-10.787, 0.06, None),
        (6.798, 1.0, 1.618),
        (-14.204, 0.6, 1.834),  # 15
        (3.969, d16, None),
        (-27.497, 0.85, 1.585),
        (-11.087, 0.37, None),
        (INF, 0.368, 1.51633),
        (INF, 3.5743, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8699145B2/example-4")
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
