"""Zoom lens, 7 elements, 28.97 to 96.61 mm, f/5.8 to 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d15
    1: (3.6, 10.71, 6.612219),
    2: (9.23, 5.43, 24.7276),
    3: (16.71, 2.15, 48.35124),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00011802, -1.3155e-06, 4.6122e-08, -8.399e-10),
    12: (0.0, 7.4366e-05, 7.3536e-07, -4.8394e-09, 3.6179e-11),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-26.1046, 1.7194, 1.84666),  # 1
        (-43.0582, 0.1648, None),
        (30.5591, 2.7695, 1.51633),
        (-45.8224, d4, None),
        (INF, 1.3, None),  # 5
        (-11.6219, 2.1058, 1.741),
        (-820.5624, 0.2, None),
        (25.3615, 3.2021, 1.51823),
        (-18.2603, 0.4674, None),
        (-503.4798, 2.9128, 1.58313),  # 10
        (-13.3757, d11, None),
        (-21.8387, 2.5, 1.52542),
        (-21.3079, 3.1286, None),
        (-11.5619, 1.4496, 1.7859),
        (-118.5199, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-1")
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
