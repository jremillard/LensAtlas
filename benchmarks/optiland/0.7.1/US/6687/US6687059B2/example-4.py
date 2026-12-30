"""Zoom lens, 13 elements, 7.002 to 21 mm, f/2.01 to 2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.35  # no value depends on it

POSITIONS = {  # d7, d12, d18, d23
    1: (39.70727, 2.1, 11.97541, 2.4),
    2: (10.23382, 7.38565, 6.6898, 7.68554),
    3: (1.5, 13.07541, 1.0, 13.37542),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -3.9486e-05, -3.9019e-08, 0.0),
    11: (0.0, -2.2138e-05, -6.3498e-08, 7.7855e-11),
    22: (0.0, -3.1795e-06, 6.2923e-08, -1.0846e-10),
}  # fmt: skip


def rows(d7, d12, d18, d23):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (27.3769, 1.5, 1.7859),  # 1
        (14.1723, 6.5, None),
        (78.1671, 1.5, 1.6968),
        (21.558, 3.0, None),
        (-126.7015, 4.5, 1.72825),  # 5
        (-32.4354, 1.5, 1.60311),
        (96.6504, d7, None),
        (-26.7539, 0.9, 1.80518),
        (-181.1768, 4.5, 1.56384),
        (-19.0577, 0.2, None),  # 10
        (18.7226, 4.5, 1.6935),
        (-73.0693, d12, None),
        (INF, 2.7647, None),
        (-50.6452, 3.0, 1.84666),
        (-19.2095, 1.0, 1.56384),  # 15
        (17.1621, 3.0, None),
        (-32.6944, 1.0, 1.6968),
        (-72.4992, d18, None),
        (2586.4779, 1.2, 1.84666),
        (13.1575, 6.0, 1.56384),  # 20
        (-32.2541, 0.2, None),
        (26.5743, 5.0, 1.6935),
        (-34.4285, d23, None),
        (INF, 17.0, 1.51633),
        (INF, 1.0, None),  # 25
        (INF, 1.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.52249),
        (INF, 1.3394, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6687059B2/example-4")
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
