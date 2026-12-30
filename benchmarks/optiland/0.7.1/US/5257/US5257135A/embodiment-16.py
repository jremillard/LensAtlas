"""Zoom lens, 6 elements, 28.8 to 82.5 mm, f/4.6 to 5.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 26.237, 37.68014),
    2: (5.858, 11.564, 49.35163),
    3: (21.834, 1.5, 54.80552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 5.7271e-06, -1.204e-08, 3.0524e-11, 0.0, 0.0),
    3: (0.0, -1.207e-06, -2.638e-08, 6.9558e-11, 0.0, 0.0),
    4: (0.0, -3.6144e-06, 1.6815e-09, 2.8233e-11, 0.0, 0.0),
    5: (0.0, 1.0896e-05, -2.7661e-07, 1.6531e-09, -6.8196e-12, 1.5593e-14),
    7: (0.0, -4.3856e-05, 3.2427e-07, 1.9815e-09, -1.58e-11, 3.0629e-14),
    8: (0.0, -7.3641e-05, 2.2588e-07, -1.0888e-09, -1.2742e-12, -2.7488e-14),
    10: (0.0, -1.7075e-05, 4.7819e-08, -2.4037e-09, 1.9222e-11, -5.4054e-14),
    12: (0.0, 3.2772e-05, 2.3001e-08, -1.0506e-09, 0.0, 0.0),
    13: (0.0, 9.8033e-05, 2.2288e-07, 2.6523e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (500.0, 1.547, 1.77551),  # 1
        (36.223, 0.987, None),
        (26.954, 7.0, 1.6968),
        (-115.007, d4, None),
        (2459.963, 1.567, 1.7725),  # 5
        (12.547, 4.91, None),
        (42.165, 2.675, 1.70055),
        (-1399.991, d8, None),
        (INF, 1.901, None),
        (15.852, 4.987, 1.618),  # 10
        (-59.042, 5.372, None),
        (-46.398, 5.824, 1.84666),
        (125.497, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5257135A/embodiment-16")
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
