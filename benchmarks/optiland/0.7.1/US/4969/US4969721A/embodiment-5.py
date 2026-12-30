"""Zoom lens, 9 elements, 9.27 to 26.19 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d23
    1: (0.6, 0.8, 13.816, 0.237511),
    2: (7.63, 1.582, 6.004, 0.237576),
    3: (13.116, 0.8, 1.3, 0.23757),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -0.00026854, 1.3179e-06, -2.8548e-08),
}  # fmt: skip


def rows(d4, d8, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (20.3585, 1.5, 1.84666),  # 1
        (15.4113, 0.32, None),
        (16.3678, 5.2, 1.6968),
        (289.7401, d4, None),
        (53.8105, 0.9, 1.834),  # 5
        (8.8546, 2.3, None),
        (-18.1138, 0.9, 1.6968),
        (36.9531, d8, None),
        (22.7181, 2.2, 1.84666),
        (-24.0, 1.0, 1.6968),  # 10
        (44346.888, d11, None),
        (INF, 1.5, None),
        (10.7102, 6.2055, 1.70154),
        (-23.6782, 0.2, None),
        (-14.1954, 1.0, 1.84666),  # 15
        (13.929, 2.8026, None),
        (17.408, 5.0, 1.6968),
        (-11.4365, 4.0, None),
        (INF, 10.1, 1.51633),
        (INF, 5.1, 1.54771),  # 20
        (INF, 1.21, None),
        (INF, 0.6, 1.48749),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4969721A/embodiment-5")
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
