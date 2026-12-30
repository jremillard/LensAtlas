"""Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.8 to 2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (1.0, 17.978, 6.53, 2.747, 1.26025),
    2: (10.876, 8.103, 3.723, 5.555, 1.259276),
    3: (17.778, 1.2, 7.277, 2.0, 1.260984),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00044224, -1.7987e-06, -1.1666e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (43.7901, 1.2, 1.80518),  # 1
        (23.2327, 6.17, 1.60311),
        (-96.6864, 0.15, None),
        (18.6501, 2.59, 1.60311),
        (31.359, d5, None),  # 5
        (27.2301, 0.9, 1.65844),
        (6.9714, 3.5, None),
        (-9.1811, 0.8, 1.60311),
        (9.1811, 2.3, 1.80518),
        (65.7228, d10, None),  # 10
        (INF, 1.4, None),
        (7.3212, 5.453, 1.58913),
        (-18.0242, 0.15, None),
        (11.8864, 0.8, 1.84666),
        (5.6861, d15, None),  # 15
        (9.4173, 2.7, 1.56873),
        (297.2498, d17, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.6, 1.48749),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5189558A/embodiment-19")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
