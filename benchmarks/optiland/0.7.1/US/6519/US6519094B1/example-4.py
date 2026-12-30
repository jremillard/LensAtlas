"""Zoom lens, 11 elements, 3.01 to 63.339 mm, f/1.658 to 2.815. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.7, 21.74, 8.31, 2.005, 3.289806),
    2: (16.844, 5.596, 2.833, 7.482, 3.286677),
    3: (20.271, 2.17, 6.224, 4.091, 3.274074),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-2.17323, -3.00532e-06, 1.80852e-05, 0.0, 0.0),
    11: (0.34951, -0.000130368, 2.30684e-06, 0.0, 0.0),
    12: (0.0, 0.000286442, 5.29233e-06, 6.19535e-08, -7.62238e-11),
    19: (-154.293, -1.12885e-05, 3.07635e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (37.65, 0.8, 1.80518),  # 1
        (20.17, 5.0, 1.58913),
        (-178.03, 0.15, None),
        (19.5, 2.8, 1.60311),
        (52.8, d5, None),  # 5
        (52.8, 0.6, 1.805),
        (4.06, 2.62, None),
        (-10.74, 0.8, 1.60602),
        (5.3, 2.1, 1.80518),
        (59.61, d10, None),  # 10
        (8.92, 2.2, 1.60602),
        (23.47, 0.5, None),
        (14.02, 1.8, 1.60602),
        (-27.64, 0.45, None),
        (23.84, 0.6, 1.84666),  # 15
        (9.11, d16, None),
        (8.85, 0.6, 1.68893),
        (4.52, 2.55, 1.60602),
        (-45.02, d19, None),
        (INF, 2.8, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519094B1/example-4")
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
