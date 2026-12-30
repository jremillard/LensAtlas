"""Zoom lens, 8 elements, 39 to 136 mm, f/5.3 to 12.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15
    1: (3.3, 11.28, 11.75499),
    2: (1.8, 4.6, 43.86546),
    3: (0.25, 2.09, 87.85309),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 3.449e-05, 1.13e-07, -3.563e-11),
    12: (0.0, 4.819e-05, 1.967e-07, 2.049e-09),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (24.283, 1.8, 1.5),  # 1
        (25.9, 1.64, None),
        (-22.836, 1.4, 1.7433),
        (88.74, 1.9, 1.67912),
        (-88.74, d5, None),  # 5
        (17.123, 5.3, 1.48749),
        (-15.549, 1.6, 1.81506),
        (-39.222, 1.33, None),
        (125.886, 3.0, 1.73077),
        (-31.796, 1.0, None),  # 10
        (INF, d11, None),
        (-43.251, 2.8, 1.58547),
        (-20.3, 4.11, None),
        (-10.658, 1.8, 1.775),
        (-77.246, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6519093B2/embodiment-1")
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
