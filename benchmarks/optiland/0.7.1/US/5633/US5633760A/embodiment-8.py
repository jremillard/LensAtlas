"""Zoom lens, 7 elements, 28.38 to 54.866 mm, f/4 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (11.9008, 6.715769),
    2: (6.4986, 19.786182),
    3: (3.0199, 36.057674),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.457, -1.71e-07, 4.114e-08, 2.723e-10, -1.362e-11),
    2: (9.47, 3.709e-05, 7.716e-08, 3.758e-09, -3.62e-11),
    11: (-2.863, 3.606e-05, 1.461e-07, 6.054e-10, 1.994e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-118.115, 1.3764, 1.7424),  # 1
        (31.1598, 3.2239, None),
        (27.2609, 3.8163, 1.66755),
        (-27.0308, 0.4001, None),
        (-16.0676, 1.2558, 1.80384),  # 5
        (15.7992, 3.6623, 1.57501),
        (-18.1716, 0.1256, None),
        (49.2616, 3.6163, 1.5186),
        (-15.3497, 1.5463, None),
        (INF, d10, None),  # 10
        (-41.2061, 4.0025, 1.7424),
        (-27.4875, 5.2595, None),
        (-10.4981, 1.2558, 1.67003),
        (-60.5192, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-8")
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
