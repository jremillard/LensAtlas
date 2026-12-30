"""Projection lens, 9 elements, 20.1 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (14.049951, 5.11784e-06, -3.24162e-09, 1.73489e-12, -2.19309e-16),
    2: (-0.947031, 4.90511e-06, -4.46777e-09, 3.04698e-12, -6.36315e-16),
    17: (-30.0, 2.13445e-06, -1.13398e-08, -1.10003e-12, 6.2664e-15),
    18: (30.0, 4.20107e-06, -3.3876e-09, -5.29001e-12, 8.78067e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (144.53758, 6.52, 1.49091),  # 1
    (124.56847, 0.3, None),
    (80.12001, 2.0, 1.6968),
    (33.49008, 8.37, None),
    (97.73254, 2.0, 1.61293),  # 5
    (54.64791, 0.3, None),
    (57.54407, 2.0, 1.63854),
    (37.18815, 55.0, None),
    (40.36627, 2.83, 1.80518),
    (253.86377, 0.3, None),  # 10
    (INF, 25.92, None),
    (-32.91364, 2.0, 1.80518),
    (30.11748, 12.65, 1.713),
    (-63.30667, 0.5, None),
    (49.75426, 14.43, 1.6968),  # 15
    (-75.75062, 0.3, None),
    (88.037, 2.9, 1.49091),
    (676.25798, 6.0, None),
    (INF, 38.0, 1.5168),
    (INF, 9.145628, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5973848A/embodiment-1")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
