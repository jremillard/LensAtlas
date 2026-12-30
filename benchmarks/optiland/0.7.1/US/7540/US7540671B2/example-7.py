"""Zoom lens, 6 elements, 4.4 to 13.2 mm, f/2.8 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d5, d6, d10, d12, d14
    1: (0.21, 4.45, 1.86, 0.36, 3.24, 0.715066),
    2: (1.63, 1.68, 1.55, 1.53, 3.73, 0.679135),
    3: (3.0, 0.16, 0.1, 2.25, 4.61, 0.697641),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000390951, -1.51396e-05, -1.67063e-07, 0.0),
    3: (-8.941, -0.00225798, 0.000184228, -6.78364e-06, 0.0),
    7: (0.149, -0.00576087, -0.000303438, -0.000186281, 1.78319e-05),
    10: (-0.789, 0.0146423, 0.00170602, -0.000102432, 0.0),
    11: (-1.302, 0.0014275, 3.40229e-05, -3.10139e-06, 0.0),
}  # fmt: skip


def rows(d2, d5, d6, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (16.444, 1.11, 1.497),  # 1
        (-10.268, d2, None),
        (-6.588, 0.6, 1.816),
        (4.66, 0.81, 1.84666),
        (10.739, d5, None),  # 5
        (INF, d6, None),
        (2.889, 1.73, 1.72916),
        (-6.939, 0.1, None),
        (-296.907, 1.0, 1.84666),
        (2.764, d10, None),  # 10
        (10.958, 0.69, 1.84666),
        (-38.512, d12, None),
        (INF, 0.5, 1.51633),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7540671B2/example-7")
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
