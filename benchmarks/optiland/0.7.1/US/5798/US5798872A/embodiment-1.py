"""Zoom lens, 9 elements, 4.8 to 14.4 mm, f/2.8 to 4.36. Optiland 0.7.1.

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

POSITIONS = {  # d2, d7, d11, d17
    1: (1.53999, 11.66566, 8.25015, 1.0),
    2: (8.31778, 4.88786, 5.81382, 3.43633),
    3: (11.20353, 2.00212, 1.5, 7.75015),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00012573, -4.643e-06, 7.2449e-08),
    12: (0.0, -0.00030005, -3.9441e-07, -6.4617e-08),
}  # fmt: skip


def rows(d2, d7, d11, d17):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (30.2217, 3.2, 1.48749),  # 1
        (-404.5108, d2, None),
        (28.5136, 1.0, 1.7725),
        (5.627, 3.9224, None),
        (-25.7015, 1.0, 1.48749),  # 5
        (11.1428, 2.8, 1.72825),
        (69.3916, d7, None),
        (INF, 1.0, None),
        (13.6604, 2.1169, 1.6968),
        (679.9383, 1.0, 1.56732),  # 10
        (12.3125, d11, None),
        (7.6136, 3.285, 1.713),
        (-113.6101, 0.15, None),
        (22.587, 0.9866, 1.84666),
        (7.0202, 0.8546, None),  # 15
        (23.7991, 2.2, 1.7725),
        (-19.5845, d17, None),
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.1, 1.51633),  # 20
        (INF, 4.22, 1.617),
        (INF, 1.0, None),
        (INF, 0.8, 1.51633),
        (INF, 1.1997, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5798872A/embodiment-1")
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
