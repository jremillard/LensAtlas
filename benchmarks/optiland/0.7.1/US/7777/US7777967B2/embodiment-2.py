"""Zoom lens, 10 elements, 5.98 to 28.11 mm, f/2.77 to 5.33. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d11, d16, d18, d22
    1: (33.68, 2.0, 5.39, 3.5, 1.199072),
    2: (10.02, 3.26, 3.38, 11.5, 1.319294),
    3: (2.0, 7.55, 18.62, 12.92, 1.101535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.000105096, -8.55125e-08, -4.29449e-09, 3.5115e-11, -1.28629e-13),
    4: (0.0, 0.000158008, -4.30492e-07, 1.33889e-08, -1.91542e-10, 0.0),
    7: (0.0, -2.10795e-05, -4.22243e-07, 8.2129e-10, -7.39595e-11, 0.0),
    10: (0.0, -0.000123362, -1.2939e-06, -2.37575e-09, -4.44832e-10, 0.0),
    13: (0.0, -0.000158521, -1.15517e-06, 1.35463e-07, -4.96443e-09, 0.0),
    17: (0.0, -1.72387e-05, 4.01376e-07, -1.52468e-08, 2.23354e-10, 0.0),
}  # fmt: skip


def rows(d6, d11, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (26.295, 0.8, 1.835),  # 1
        (13.278, 4.65, None),
        (-101.975, 1.76, 1.62041),
        (11.365, 1.92, None),
        (15.664, 2.28, 1.84666),  # 5
        (26.96, d6, None),
        (8.631, 1.25, 1.62004),
        (6.844, 2.23, 1.48749),
        (13.778, 2.79, None),
        (11.679, 2.21, 1.62041),  # 10
        (-68.086, d11, None),
        (INF, 1.2, None),
        (54.706, 0.8, 1.835),
        (7.217, 2.9, 1.60311),
        (-4.994, 0.8, 1.62004),  # 15
        (32.43, d16, None),
        (-46.368, 1.72, 1.84666),
        (-17.828, d18, None),
        (INF, 0.93, 1.54892),
        (INF, 0.8, None),  # 20
        (INF, 0.5, 1.5),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7777967B2/embodiment-2")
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
