"""Zoom lens, 8 elements, 39.262 to 110.687 mm, f/4.76 to 10.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15
    1: (12.77, 8.859076),
    2: (5.63, 32.74788),
    3: (1.56, 71.14175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.016, -0.000102484, -6.9414e-07, 1.98592e-09, -1.51044e-10, 1.75963e-12),
    11: (-12.626, -5.24756e-05, -5.68158e-07, 5.9637e-09, -1.37564e-10, 6.36714e-13),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (743.179, 1.34, 1.7432),  # 1
        (55.009, 0.5, None),
        (31.611, 2.0, 1.52542),
        (30.922, 3.23, None),
        (55.619, 2.12, 1.62004),  # 5
        (14.705, 7.43, 1.56384),
        (-14.705, 1.0, None),
        (INF, d8, None),
        (-163.4, 1.3, 1.58313),
        (77.784, 0.3, 1.5254),  # 10
        (59.936, 1.33, None),
        (49.749, 4.0, 1.58144),
        (-64.921, 4.45, None),
        (-10.794, 1.55, 1.713),
        (-45.518, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6480342B1/embodiment-3")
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
