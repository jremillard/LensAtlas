"""Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.64 to 5.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.51  # no value depends on it

POSITIONS = {  # d6, d19
    1: (23.7984, 20.021362),
    2: (7.8948, 29.36059),
    3: (1.0, 40.94353),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3871, 1.9233e-05, 1.447e-07, 1.3914e-09, 1.595e-12),
    14: (-0.8635, -3.4023e-05, 1.6026e-06, -2.1064e-07, 7.1553e-09),
    19: (-9.5088, 0.00024559, 2.7667e-06, -3.1696e-08, 4.6513e-10),
}  # fmt: skip


def rows(d6, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (25.0, 1.8, 1.77377),  # 1
        (8.2, 5.44, None),
        (195.9606, 0.8, 1.755),
        (27.4972, 1.32, None),
        (16.4792, 2.39, 1.84666),  # 5
        (33.0474, d6, None),
        (48.1225, 0.8, 1.8081),
        (29.9061, 1.89, 1.6516),
        (-48.2389, 2.96, None),
        (9.6847, 1.93, 1.603),  # 10
        (26.0017, 1.0, None),
        (INF, 1.3, None),
        (-34215.152, 0.8, 1.8208),
        (16.7358, 1.76, None),
        (20.3058, 1.72, 1.497),  # 15
        (-90.6802, 0.8, 1.834),
        (17.5527, 0.44, None),
        (12.3817, 2.16, 1.6691),
        (-74.1839, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8934176B2/example-12")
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
