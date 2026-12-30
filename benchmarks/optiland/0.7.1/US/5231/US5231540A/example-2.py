"""Zoom lens, 10 elements, 4.635 to 26.19 mm, f/1.21 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.23  # no value depends on it

POSITIONS = {  # d3, d8, d13, d15, d19
    1: (0.7, 9.536, 2.6177, 1.8379, 1.005057),
    2: (5.4874, 4.7486, 1.33, 3.1256, 1.005049),
    3: (9.236, 1.0, 2.4191, 2.0365, 1.005061),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.6482e-05, 8.5614e-08, -1.1304e-08, 1.1999e-10),
    10: (0.0, -0.00053816, -2.6993e-05, 8.9122e-07, -2.7294e-08),
    14: (0.0, -0.0010114, -1.856e-05, 5.0994e-07, -7.9841e-09),
}  # fmt: skip


def rows(d3, d8, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (13.1382, 1.0, 1.84666),  # 1
        (9.4081, 6.395, 1.58913),
        (-45.198, d3, None),
        (125.1694, 0.8, 1.6968),
        (5.3509, 1.568, None),  # 5
        (-7.3911, 0.8, 1.618),
        (6.216, 1.669, 1.84666),
        (22.4163, d8, None),
        (INF, 1.1, None),
        (6.0, 5.402, 1.58913),  # 10
        (-17.7551, 0.031, None),
        (57.453, 0.8, 1.84666),
        (7.2808, d13, None),
        (7.012, 3.89, 1.56384),
        (-9.7668, d15, None),  # 15
        (INF, 4.0, 1.51633),
        (INF, 1.0, None),
        (INF, 0.79, 1.48749),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5231540A/example-2")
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
