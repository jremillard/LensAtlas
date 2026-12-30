"""Zoom lens, 7 elements, 39.106 to 101.626 mm, f/4.6 to 9.2. Optiland 0.7.1.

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

POSITIONS = {  # d9, d15
    1: (16.54, 6.98139),
    2: (7.87, 31.732922),
    3: (2.5, 71.573246),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.31061, 1.00985e-05, -2.65368e-07, 7.22642e-09, -6.36863e-11),
    11: (0.29985, -6.08525e-06, 8.98227e-08, -1.0719e-09, 2.45612e-12),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (16.906, 1.89, 1.56732),  # 1
        (35.108, 2.03, None),
        (-16.417, 1.5, 1.835),
        (16.259, 0.12, None),
        (16.783, 4.15, 1.58913),  # 5
        (-18.991, 0.1, None),
        (66.604, 4.72, 1.58313),
        (-17.731, 0.5, None),
        (INF, d9, None),
        (-61.845, 2.99, 1.70154),  # 10
        (-20.864, 2.83, None),
        (-15.682, 1.5, 1.7433),
        (-929.844, 3.28, None),
        (-21.191, 1.8, 1.5168),
        (-40.39, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5576891A/embodiment-18")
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
