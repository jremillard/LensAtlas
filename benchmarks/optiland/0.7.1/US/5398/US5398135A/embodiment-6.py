"""Zoom lens, 7 elements, 38.7 to 102.9 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (16.12, 7.515165),
    2: (8.51, 30.83172),
    3: (3.8, 69.21968),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.6213, 7.61001e-06, 1.01674e-08, 2.7077e-10, 1.52676e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (19.4, 2.35, 1.54814),  # 1
        (53.998, 1.56, None),
        (-18.963, 1.5, 1.883),
        (79.207, 1.53, None),
        (181.883, 5.0, 1.49831),  # 5
        (-22.408, 0.1, None),
        (32.455, 3.34, 1.497),
        (-20.641, d8, None),
        (-53.097, 3.11, 1.54072),
        (-16.913, 2.37, None),  # 10
        (-16.665, 1.5, 1.755),
        (-143.137, 3.58, None),
        (-14.872, 1.5, 1.497),
        (-38.475, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398135A/embodiment-6")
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
