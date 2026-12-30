"""Zoom lens, 8 elements, 10.3 to 26.2 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (1.017, 0.8, 9.836, 1.16006),
    2: (5.988, 1.906, 3.759, 1.160077),
    3: (9.853, 0.8, 1.0, 1.160289),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00077726, -1.0124e-05, -2.6498e-07),
    17: (0.0, -0.00072595, 1.6787e-05, -6.225e-06),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (17.3276, 0.9, 1.84666),  # 1
        (12.533, 0.2331, None),
        (13.0337, 4.3794, 1.6968),
        (972.9636, d4, None),
        (288.8612, 0.7, 1.6968),  # 5
        (10.9586, 1.4672, None),
        (-19.1585, 0.7, 1.617),
        (13.4611, d8, None),
        (21.4719, 1.6, 1.84666),
        (105.6096, d10, None),  # 10
        (INF, 0.9, None),
        (6.4715, 3.5836, 1.72),
        (-14.2085, 0.3286, None),
        (11.588, 0.8, 1.80518),
        (3.9376, 1.2725, None),  # 15
        (15.0, 2.0547, 1.6935),
        (-157.4456, 4.1674, None),
        (INF, 1.6, 1.51633),
        (INF, 4.4, 1.54771),
        (INF, 0.5, None),  # 20
        (INF, 0.6, 1.51633),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5315438A/example-8")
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
