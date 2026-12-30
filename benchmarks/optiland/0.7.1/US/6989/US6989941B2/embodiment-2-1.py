"""Zoom lens, 8 elements, 2.94 to 7.64 mm, f/1 to 1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.15  # no value depends on it

POSITIONS = {  # d7, d8, d16, d18
    1: (10.23, 7.91, 1.0, 4.071158),
    2: (1.88, 0.7, 8.21, 4.062019),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-0.152, -0.0002310907, 0.0002275012, -7.438302e-05, 7.099849e-06, 2.000679e-06, -1.989522e-07, -1.7456e-08, -8.997591e-10),
    12: (0.0, -0.0002955954, 0.001114541, -0.0002002991, 3.612408e-05, 1.808953e-06, -5.769186e-07, -4.19317e-08, 3.45247e-09),
}  # fmt: skip


def rows(d7, d8, d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (22.133, 0.75, 1.83481),  # 1
        (9.805, 0.649, None),
        (12.012, 0.7, 1.83481),
        (6.059, 4.356, None),
        (-10.465, 0.937, 1.69895),  # 5
        (11.461, 3.132, 1.92286),
        (-45.315, d7, None),
        (INF, d8, None),
        (11.483, 4.281, 1.62041),
        (-741.726, 0.109, None),  # 10
        (9.777, 3.277, 1.497),
        (INF, 0.571, None),
        (51.363, 0.75, 1.92286),
        (9.948, 0.678, None),
        (14.31, 3.994, 1.58913),  # 15
        (-12.079, d16, None),
        (INF, 4.0, 1.51633),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989941B2/embodiment-2-1")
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
print(json.dumps(out))
