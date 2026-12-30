"""Zoom lens, 8 elements, 36.502 to 102.011 mm, f/2.86 to 5.89. Optiland 0.7.1.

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
    1: (27.494, 7.046399),
    2: (10.798, 17.47031),
    3: (0.8, 34.90278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.826032, -1.59268e-05, -2.02221e-07, 1.71579e-10, -8.91756e-12),
    16: (-0.68231, -1.0267e-05, 3.80139e-08, -3.14282e-10, 9.29129e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-94.788, 0.8, 1.883),  # 1
        (32.72, 1.478, None),
        (35.423, 3.526, 1.84666),
        (161.893, d4, None),
        (17.416, 6.092, 1.51728),  # 5
        (-43.366, 0.8, 1.7552),
        (-103.785, 3.408, None),
        (INF, 1.616, None),
        (29.419, 4.939, 1.48749),
        (-22.746, 0.1, None),  # 10
        (-23.002, 0.8, 1.883),
        (138.588, 5.545, None),
        (INF, 14.545, None),
        (54.944, 2.549, 1.80518),
        (530.38, 7.382, None),  # 15
        (-12.995, 0.8, 1.497),
        (-82.993, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-14")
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
