"""Zoom lens, 7 elements, 28.381 to 54.881 mm, f/4.1 to 8.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (10.2098, 7.146428),
    2: (5.8355, 19.273486),
    3: (3.0198, 34.367918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-99.0, 5.381e-05, -8.323e-07, -5.029e-09, 1.014e-10),
    2: (6.91, 0.0001272, -3.605e-07, -1.576e-08, 5.002e-11),
    10: (-4.119, 4.964e-05, 5.815e-07, -3.636e-09, 9.267e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-130.9715, 1.3814, 1.7424),  # 1
        (20.3972, 2.0093, None),
        (22.0524, 2.2604, 1.7552),
        (397.2898, 1.6325, 1.80384),
        (11.6248, 3.0139, 1.48749),  # 5
        (-24.3855, 2.2604, None),
        (121.4281, 2.6372, 1.5186),
        (-11.2719, 1.507, None),
        (INF, d9, None),
        (-40.2721, 2.7628, 1.7424),  # 10
        (-31.8522, 5.6511, None),
        (-9.0519, 1.507, 1.62041),
        (-44.1496, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633760A/embodiment-18")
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
