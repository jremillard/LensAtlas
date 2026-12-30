"""Zoom lens, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d21
    1: (0.17, 2.46, 0.67, 0.17, 0.4676927),
    2: (1.66, 0.97, 0.3, 0.55, 0.4642567),
    3: (2.53, 0.1, 0.68, 0.17, 0.4653305),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-0.776778, -0.00905299, -0.00293558),
    16: (-0.542795, -0.074932, -0.0434855),
    17: (-0.504954, 0.00308511, -0.0214105),
}  # fmt: skip


def rows(d5, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (31.0449, 0.1707, 1.92286),  # 1
        (3.3675, 1.1585, 1.834),
        (-13.1435, 0.0366, None),
        (3.0247, 0.5293, 1.834),
        (7.0452, d5, None),  # 5
        (5.4044, 0.122, 1.883),
        (0.944, 0.4902, None),
        (-1.1347, 0.122, 1.60311),
        (1.6113, 0.3976, 1.84666),
        (-25.7337, d10, None),  # 10
        (1.34447, 0.639, 1.6691),
        (-14.2968, 0.1707, None),
        (INF, 0.2195, None),
        (2.1993, 0.122, 1.92286),
        (1.1447, d15, None),  # 15
        (1.22405, 0.5341, 1.58313),
        (-2.71745, d17, None),
        (3.8477, 0.122, 1.84666),
        (1.3705, 0.4268, None),
        (INF, 0.8537, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5751496A/embodiment-1")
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
