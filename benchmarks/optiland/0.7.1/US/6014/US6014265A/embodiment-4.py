"""Zoom lens, 7 elements, 30.5 to 117 mm, f/3.9 to 11.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13, d15
    1: (1.147, 3.321, 10.057, 6.998),
    2: (10.942, 1.706, 4.613, 30.414),
    3: (26.87, 0.2, 2.047, 67.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (1.34221, 0.00027522, 6.11657e-07, 6.53307e-08, -6.04534e-10),
    14: (-0.09533, 0.00010496, 1.20141e-07, 5.65953e-09, 0.0),
}  # fmt: skip


def rows(d4, d9, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (30.833, 4.166, 1.84666),  # 1
        (24.289, 0.1, None),
        (22.307, 3.58, 1.48749),
        (56.12, d4, None),
        (INF, 1.691, None),  # 5
        (-10.374, 1.5, 1.6393),
        (-18.85, 0.2, None),
        (49.204, 3.256, 1.56384),
        (-11.983, d9, None),
        (-165.021, 1.5, 1.788),  # 10
        (25.722, 1.769, None),
        (-379.466, 4.269, 1.60311),
        (-12.261, d13, None),
        (-11.302, 1.5, 1.48749),
        (55.984, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-4")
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
