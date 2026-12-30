"""Zoom lens, 5 elements, 39.199 to 79.774 mm, f/4.66 to 9.48. Optiland 0.7.1.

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
    1: (10.67, 10.17699),
    2: (4.76, 28.688701),
    3: (1.46, 49.713864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (14.23, 7.46113e-05, -1.66325e-08, 2.53796e-08, -1.67279e-10),
    7: (49.185, 9.28059e-05, 3.32555e-07, 1.17637e-08, -4.13144e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (31.947, 1.27, 1.49241),  # 1
        (33.707, 1.29, None),
        (409.141, 1.18, 1.58144),
        (10.281, 11.97, 1.51823),
        (-12.888, 0.66, None),  # 5
        (INF, d6, None),
        (-58.864, 2.19, 1.52542),
        (-48.058, 6.83, None),
        (-9.816, 2.02, 1.52542),
        (-42.163, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195210B1/embodiment-7")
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
