"""Zoom lens, 6 elements, 39.15 to 116.43 mm, f/4.64 to 10.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 3.043, 14.952, 9.737),
    2: (5.221, 6.685, 7.063, 31.744),
    3: (9.837, 9.003, 2.0, 68.918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5464, 7.1858e-05, 2.5263e-07, -5.2903e-11, 1.2826e-11),
    12: (-1.1783, 1.788e-05, 1.4896e-07, 1.512e-09, 3.5627e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-44.376, 1.8, 1.78472),  # 1
        (-1897.3346, 0.15, None),
        (22.6448, 2.3, 1.51823),
        (128.221, d4, None),
        (25.7558, 2.1, 1.6727),  # 5
        (109.3944, 1.5, None),
        (INF, d7, None),
        (-15.5145, 1.6, 1.78472),
        (-23.2694, 3.2938, None),
        (156.633, 3.8, 1.52542),  # 10
        (-17.051, d11, None),
        (-14.7576, 1.9, 1.52542),
        (98.3688, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014265A/embodiment-18")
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
