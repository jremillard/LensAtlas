"""Zoom lens, 5 elements, 7.21 to 20.4 mm, f/2.8 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d5, d11
    1: (28.76, 12.233, 17.620359),
    2: (10.574, 8.181, 21.672217),
    3: (3.9, 1.1, 28.752932),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 6.0904e-05, 1.2875e-07, 4.7724e-10),
    11: (0.0, 8.3648e-05, 4.1216e-07, -6.61e-08),
}  # fmt: skip


def rows(d4, d5, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-233.7665, 3.0, 1.49216),  # 1
        (7.8592, 4.619, None),
        (10.4222, 3.0, 1.5832),
        (13.9521, d4, None),
        (INF, d5, None),  # 5
        (13.5633, 4.1711, 1.697),
        (-22.54, 2.34, None),
        (-8.6821, 1.2, 1.5832),
        (9.6628, 0.6199, None),
        (13.0467, 3.9981, 1.49216),  # 10
        (-8.2939, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999007A/embodiment-1")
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
