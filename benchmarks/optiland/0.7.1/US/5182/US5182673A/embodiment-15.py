"""Zoom lens, 8 elements, 36.499 to 101.997 mm, f/2.86 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.172, 7.164108),
    2: (11.052, 17.39886),
    3: (0.8, 34.52012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-4.002919, -1.86006e-05, -2.02706e-07, 1.8226e-10, -7.14893e-12),
    16: (-0.70535, -7.59698e-06, 3.04099e-08, -3.14089e-10, 3.98054e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-93.737, 0.8, 1.91044),  # 1
        (29.485, 1.143, None),
        (31.487, 4.299, 1.84701),
        (232.191, d4, None),
        (17.5, 6.452, 1.50451),  # 5
        (-40.845, 0.8, 1.8847),
        (-83.846, 3.962, None),
        (INF, 0.889, None),
        (33.759, 4.794, 1.50764),
        (-23.442, 0.1, None),  # 10
        (-25.203, 0.8, 1.91044),
        (267.878, 6.04, None),
        (INF, 15.358, None),
        (170.032, 2.257, 1.8939),
        (-128.398, 6.334, None),  # 15
        (-12.593, 0.8, 1.50451),
        (-88.621, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-15")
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
