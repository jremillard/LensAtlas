"""Zoom lens, 7 elements, 6.44 to 18.35 mm, f/2.88 to 5.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (16.1, 5.74, 0.484798),
    2: (7.19, 9.78, 0.502689),
    3: (1.9, 16.68, 0.462383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.00018905, -6.3356e-06, 5.48211e-07, -1.24422e-08, 9.66414e-11),
    2: (0.0, -0.000690989, -2.27591e-05, 9.80775e-07, -1.60974e-08, -2.94067e-10),
    7: (0.0, 2.51158e-05, -1.02262e-05, 9.35076e-08, 0.0, 0.0),
    8: (0.0, 0.000617417, -1.06365e-05, 6.94253e-07, 0.0, 0.0),
    13: (0.0, -0.00948491, 0.000379894, -1.24162e-05, 0.0, 0.0),
    14: (0.0, -0.00935721, 0.000415636, -9.30074e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (113.121, 1.45, 1.80139),  # 1
        (6.038, 2.27, None),
        (11.799, 1.72, 1.94595),
        (19.351, d4, None),
        (8.335, 1.41, 1.497),  # 5
        (-35.112, 0.54, None),
        (5.883, 1.36, 1.5225),
        (11.725, 1.88, None),
        (12.132, 0.61, 2.0017),
        (5.079, 2.92, None),  # 10
        (9.311, 1.29, 1.5927),
        (-58.051, d12, None),
        (-19.713, 1.06, 1.5247),
        (-80.766, 0.3, None),
        (INF, 0.64, 1.54892),  # 15
        (INF, 0.64, None),
        (INF, 0.64, 1.5168),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7453651B2/embodiment-7")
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
