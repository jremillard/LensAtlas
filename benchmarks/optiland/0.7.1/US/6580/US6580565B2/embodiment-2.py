"""Zoom lens, 10 elements, 8.1 to 28.76 mm, f/2.4 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d8, d16, d21
    1: (1.5, 19.2, 3.22, 2.005883),
    2: (8.29, 6.58, 10.78, 2.008808),
    3: (10.41, 1.55, 18.55, 2.010404),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -0.00054514, -1.0121e-05, -1.031e-07),
}  # fmt: skip


def rows(d2, d8, d16, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (35.643, 3.44, 1.48749),  # 1
        (-65.415, d2, None),
        (-98.93, 1.0, 1.83481),
        (10.61, 2.33, None),
        (-24.066, 1.0, 1.83481),  # 5
        (35.348, 2.38, None),
        (32.636, 2.18, 1.80518),
        (-34.13, d8, None),
        (INF, 0.9, None),
        (11.98, 2.25, 1.62041),  # 10
        (-361.657, 0.25, None),
        (10.143, 2.7, 1.58913),
        (-51.515, 3.4, 1.80518),
        (9.91, 1.88, None),
        (13.132, 3.09, 1.58913),  # 15
        (10.771, d16, None),
        (17.474, 1.0, 1.48749),
        (9.53, 3.27, 1.60311),
        (-306.48, 1.5, None),
        (INF, 2.0, 1.51633),  # 20
        (INF, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6580565B2/embodiment-2")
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
