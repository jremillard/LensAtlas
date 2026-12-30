"""Zoom lens, 8 elements, 5.97 to 16.87 mm, f/2.62 to 4.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (18.875, 1.887, 5.175, 0.9853378),
    2: (7.31, 7.14, 5.375, 0.9981673),
    3: (1.5, 18.785, 2.84, 0.9940657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000375046, -7.37622e-06, 4.22576e-07, -2.60845e-08, 5.93641e-10, -1.22582e-12, -1.85556e-13, 2.14071e-15),
    8: (0.0, -9.10992e-05, -2.61147e-07, -3.73517e-08, 7.83826e-10, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000203369, -5.82413e-07, 5.4079e-07, -2.24755e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 2.06221e-05, -4.65805e-06, 9.96942e-08, 1.77863e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 4.49165e-05, -8.99826e-06, 2.28409e-07, 7.3749e-10, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (42.561, 1.2, 1.7725),  # 1
        (9.2, 2.09, None),
        (20.981, 1.32, 1.7433),
        (7.274, 2.96, None),
        (15.044, 2.6, 1.7174),  # 5
        (INF, d6, None),
        (INF, 1.0, None),
        (8.93, 1.75, 1.7433),
        (33.417, 1.9, None),
        (12.84, 2.53, 1.8467),  # 10
        (5.0, 2.99, 1.4876),
        (13.447, 0.33, None),
        (61.659, 1.42, 1.5891),
        (-24.532, d14, None),
        (20.245, 1.75, 1.5891),  # 15
        (210.323, d16, None),
        (INF, 3.33, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6829102B2/embodiment-7")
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
