"""Zoom lens, 5 elements, 38.894 to 73.607 mm, f/4.66 to 8.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (10.45, 10.656724),
    2: (4.47, 29.249295),
    3: (1.83, 44.784036),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (14.925, 6.94771e-05, -8.30869e-09, 2.25167e-08, -1.19791e-10),
    7: (27.478, 0.000111705, 2.07922e-07, 2.09262e-08, -6.64371e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (28.743, 2.1, 1.49241),  # 1
        (34.714, 1.56, None),
        (330.314, 1.32, 1.60342),
        (8.291, 11.9, 1.51742),
        (-12.343, 0.63, None),  # 5
        (INF, d6, None),
        (-42.678, 2.02, 1.49241),
        (-34.045, 6.67, None),
        (-10.065, 1.52, 1.52542),
        (-50.103, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195210B1/embodiment-3")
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
