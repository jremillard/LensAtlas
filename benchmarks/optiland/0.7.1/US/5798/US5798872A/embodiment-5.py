"""Zoom lens, 8 elements, 4.8 to 14.4 mm, f/2.8 to 4.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d10, d16
    1: (1.63036, 13.38732, 7.99812, 1.05392),
    2: (9.60336, 5.41432, 5.58274, 3.4693),
    3: (13.01556, 2.00212, 1.5, 7.55204),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00025367, -7.5684e-06, -7.1059e-08),
    11: (0.0, -0.00050319, 1.6332e-06, -2.474e-07),
}  # fmt: skip


def rows(d2, d7, d10, d16):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (73.704, 2.2, 1.60311),  # 1
        (-251.3948, d2, None),
        (31.4537, 1.0, 1.7725),
        (5.9703, 2.5649, None),
        (14.8321, 1.0, 1.48749),  # 5
        (8.1922, 2.8, 1.80518),
        (11.8606, d7, None),
        (INF, 1.0, None),
        (11.183, 1.5, 1.51633),
        (14.3638, d10, None),  # 10
        (6.6376, 3.5452, 1.6779),
        (-53.0828, 0.1065, None),
        (15.6088, 1.0, 1.84666),
        (5.6915, 1.1262, None),
        (20.2174, 2.2, 1.71999),  # 15
        (-22.7437, d16, None),
        (INF, 2.1, 1.51633),
        (INF, 4.22, 1.617),
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),  # 20
        (INF, 2.4595, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-5")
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
