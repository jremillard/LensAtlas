"""Zoom lens, 10 elements, 36 to 102.001 mm, f/2.63 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (27.034, 7.087161),
    2: (10.575, 16.89951),
    3: (0.8, 33.40944),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.412064, -6.36334e-06, -3.18857e-08, 3.93288e-11, -4.37658e-13),
    17: (-0.006337, 1.44468e-05, 1.0903e-07, -4.68677e-10, 2.95538e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-77.426, 1.0, 1.835),  # 1
        (37.063, 1.958, None),
        (40.831, 3.925, 1.84666),
        (174.899, d4, None),
        (21.716, 6.452, 1.62004),  # 5
        (-328.224, 0.27, None),
        (25.296, 6.955, 1.62),
        (-36.867, 0.8, 1.7618),
        (150.371, 0.512, None),
        (533.144, 1.0, 1.8503),  # 10
        (12.879, 3.818, 1.497),
        (-212.922, 1.127, None),
        (INF, 13.649, None),
        (107.999, 7.756, 1.80518),
        (-14.599, 1.0, 1.883),  # 15
        (-91.917, 4.744, None),
        (-16.046, 1.0, 1.8042),
        (-58.721, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-30")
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
