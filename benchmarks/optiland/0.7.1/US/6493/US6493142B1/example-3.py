"""Zoom lens, 10 elements, 24.7 to 70.3 mm, f/4.6 to 10.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d21
    1: (11.4, 5.912403),
    2: (3.74, 32.565799),
    3: (1.61, 53.649712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (3.58997, 0.000257546, 2.82428e-06, 6.28954e-08, 1.99016e-09),
    19: (3.58997, -1.15099e-05, 8.06532e-07, -2.9875e-08, 4.08289e-10),
}  # fmt: skip


def rows(d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (64.099, 1.44, 1.712995),  # 1
        (254.729, 0.52, None),
        (-70.406, 1.0, 1.620041),
        (112.401, 1.0, None),
        (-64.274, 1.45, 1.834),  # 5
        (-30.941, 0.2, None),
        (-24.524, 1.0, 1.563839),
        (-2336.477, 0.55, None),
        (59.925, 1.0, 1.72727),
        (48.076, 0.65, None),  # 10
        (-65.165, 3.4, 1.51633),
        (-6.852, 1.54, 1.799516),
        (-12.587, 0.89, None),
        (-55.092, 2.3, 1.48749),
        (-9.335, 0.5, None),  # 15
        (INF, 0.1, None),
        (INF, d17, None),
        (-39.969, 2.3, 1.72782),
        (-18.079, 3.12, None),
        (-9.09, 1.7, 1.804),  # 20
        (-76.462, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493142B1/example-3")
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
