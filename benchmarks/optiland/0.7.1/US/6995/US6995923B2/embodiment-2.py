"""Compact zoom lens, 3 elements, f = 100 to 250 mm, f/2.8 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7
    1: (174.1, 41.68, 22.44),
    2: (61.24, 68.01, 108.98),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    1: (0.0, 1.1404e-05, -1.3366e-08, 1.5165e-10, -1.3646e-12, 0.0, 0.0),
    2: (0.0, -3.3916e-07, 2.8369e-07, 0.0, -3.4694e-13, 0.0, 0.0),
    4: (0.0, 0.0, -2.3561e-07, 0.0, -5.019e-14, 0.0, 1.8067e-18),
    5: (0.0, 0.0, 3.6531e-08, 0.0, 2.1973e-14, 0.0, 0.0),
    6: (0.0, -6.3592e-06, -5.0629e-07, -1.2806e-10, 0.0, 0.0, 0.0),
    7: (0.0, -2.727e-05, -1.1239e-07, -1.5389e-10, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d5, d7):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-688.53, 26.29, 1.51),  # 1
        (80.63, d2, None),
        (INF, -0.96, None),
        (102.27, 81.12, 1.51),
        (-112.27, d5, None),  # 5
        (166.5, 33.03, 1.51),
        (70.49, d7, None),
        (INF, 12.83, 1.51),
        (INF, 78.179, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995923B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
